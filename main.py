import re
import json
import os
from datetime import datetime
from typing import List, Tuple

from astrbot.api.event import filter, AstrMessageEvent
from astrbot.api.star import Context, Star, register
from astrbot.api import logger
from astrbot.api.message_components import Node, Plain


@register(
    "astrbot_plugin_fakemsg",
    "Cvandia",
    "伪造消息插件，用于伪造恶搞群友或者好友的消息",
    "0.1.9",
    "https://github.com/Cvandia/nonebot-plugin-fakemsg",
)
class FakeMsgPlugin(Star):
    def __init__(self, context: Context, config: dict = None):
        super().__init__(context, config)
        self.user_split = "|"
        self.message_split = " "
        self.admin_qq_list = []
        self.daily_limit = 0
        self.show_processing_msg = True
        self.count_file = os.path.join(os.path.dirname(__file__), "count.json")
        self.today_count = 0
        self.last_date = ""
        self.load_count()

        if config:
            self.admin_qq_list = config.get("admin_qq_list", [])
            self.daily_limit = config.get("daily_limit", 0)
            self.show_processing_msg = config.get("show_processing_msg", True)
            logger.info(f"配置已加载: admin_qq_list={self.admin_qq_list}, daily_limit={self.daily_limit}, show_processing_msg={self.show_processing_msg}")
        else:
            logger.info("未获取到配置，使用默认值")

    def load_count(self):
        try:
            if os.path.exists(self.count_file):
                with open(self.count_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    self.today_count = data.get("count", 0)
                    self.last_date = data.get("date", "")
            today = datetime.now().strftime("%Y-%m-%d")
            if self.last_date != today:
                self.today_count = 0
                self.last_date = today
                self.save_count()
        except Exception as e:
            logger.error(f"加载计数失败: {e}")
            self.today_count = 0
            self.last_date = datetime.now().strftime("%Y-%m-%d")

    def save_count(self):
        try:
            data = {"count": self.today_count, "date": self.last_date}
            with open(self.count_file, "w", encoding="utf-8") as f:
                json.dump(data, f)
        except Exception as e:
            logger.error(f"保存计数失败: {e}")

    def increment_count(self):
        today = datetime.now().strftime("%Y-%m-%d")
        if self.last_date != today:
            self.today_count = 0
            self.last_date = today
        self.today_count += 1
        self.save_count()

    def check_limit(self) -> str:
        if self.daily_limit > 0 and self.today_count >= self.daily_limit:
            return f"今日伪造消息已达上限（{self.daily_limit}条），请明天再试"
        return ""

    def on_config_update(self, config: dict):
        self.admin_qq_list = config.get("admin_qq_list", [])
        self.daily_limit = config.get("daily_limit", 0)
        self.show_processing_msg = config.get("show_processing_msg", True)
        logger.info(f"配置已更新: admin_qq_list={self.admin_qq_list}, daily_limit={self.daily_limit}, show_processing_msg={self.show_processing_msg}")

    @filter.command("fake")
    async def handle_fake_msg(self, event: AstrMessageEvent):
        if self.show_processing_msg:
            yield event.plain_result("正在伪造消息……")

        limit_check = self.check_limit()
        if limit_check:
            yield event.plain_result(limit_check)
            return

        admin_check = await self.check_admin(event)
        if admin_check:
            yield event.plain_result(admin_check)
            return

        fake_msg_list = await self.parse_fake_msg(event)
        if not fake_msg_list:
            yield event.plain_result("未解析到有效的伪造消息，请使用格式：/fake @群友 内容")
            return

        try:
            result = await self.send_forward_msg(event, fake_msg_list)
            yield result
            self.increment_count()
        except Exception as e:
            logger.error(f"发送失败: {e}")
            yield event.plain_result(f"发送失败: {e}")

    async def check_admin(self, event: AstrMessageEvent) -> str:
        message = event.message_obj
        components = message.message

        for comp in components:
            comp_class_name = comp.__class__.__name__
            if comp_class_name == "At":
                if hasattr(comp, 'qq'):
                    user_qq = str(comp.qq)
                    if user_qq in self.admin_qq_list:
                        return "伟大的造物主无法被伪造消息"
        return ""

    async def parse_fake_msg(self, event: AstrMessageEvent) -> List[Tuple[str, str, str]]:
        message = event.message_obj
        fake_msg_list = []

        components = message.message
        current_at_qq = None

        for comp in components:
            comp_class_name = comp.__class__.__name__

            if comp_class_name == "At":
                if hasattr(comp, 'qq'):
                    current_at_qq = str(comp.qq)
                else:
                    current_at_qq = ""
            elif comp_class_name == "Plain":
                if hasattr(comp, 'text'):
                    text_content = str(comp.text)
                else:
                    text_content = ""

                stripped_text = text_content.strip()
                if stripped_text.startswith("/fake"):
                    continue

                if stripped_text and current_at_qq:
                    user_msg = stripped_text

                    if not re.match(r"^\d{6,10}$", current_at_qq):
                        current_at_qq = None
                        continue

                    user_name = await self.get_user_name(current_at_qq)
                    for msg in user_msg.split(self.message_split):
                        msg = msg.strip()
                        if msg:
                            fake_msg_list.append((user_name, current_at_qq, msg))

                    current_at_qq = None

        return fake_msg_list

    async def get_user_name(self, user_qq: str) -> str:
        try:
            adapter = self.context.get_adapter()
            if adapter and hasattr(adapter, "call_api"):
                result = await adapter.call_api(
                    "get_stranger_info", user_id=int(user_qq)
                )
                return result.get("nickname", user_qq)
        except Exception as e:
            logger.warning(f"获取用户信息失败: {e}")
        return user_qq

    async def send_forward_msg(self, event: AstrMessageEvent, user_message: List[Tuple[str, str, str]]):
        nodes = []
        for name, uin, content in user_message:
            node = Node(
                uin=uin,
                name=name,
                content=[Plain(content)]
            )
            nodes.append(node)

        return event.chain_result(nodes)