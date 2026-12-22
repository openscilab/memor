# -*- coding: utf-8 -*-
"""Message class."""
from abc import ABC, abstractmethod
from typing import List, Dict, Union, Tuple, Any, Optional
import re
import datetime
import json
import copy
import xml.etree.ElementTree as ElementTree
from defusedxml import ElementTree as SafeElementTree
from warnings import warn
from .params import MEMOR_VERSION
from .params import RenderFormat
from .params import Role
from .params import XML_PATTERN
from .tokens_estimator import TokensEstimator
from .params import INVALID_ROLE_MESSAGE, MESSAGE_SIZE_WARNING, INVALID_XML_TREE_MESSAGE
from .params import DATA_SAVE_SUCCESS_MESSAGE
from .errors import MemorValidationError
from .functions import get_time_utc, generate_message_id
from .functions import _validate_string, _validate_non_negative_int
from .functions import _validate_non_negative_float, _validate_path


class Message(ABC):
    """Message class."""

    def __init__(self) -> None:
        """Message initiator."""
        self._message = ""
        self._warnings = dict()
        self._tokens = None
        self._role = Role.DEFAULT
        self._date_created = get_time_utc()
        self._mark_modified()
        self._memor_version = MEMOR_VERSION
        self._id = None

    def _mark_modified(self) -> None:
        """Mark modification."""
        self._date_modified = get_time_utc()

    def __str__(self) -> str:
        """Return string representation of Message."""
        return self.render(render_format=RenderFormat.STRING, show_warning=False)

    def __len__(self) -> int:
        """Return the length of the Message."""
        try:
            return len(self.render(render_format=RenderFormat.STRING, show_warning=False))
        except Exception:
            return 0

    def __copy__(self) -> "Message":
        """
        Return a copy of the Message.

        :return: a copy of Message
        """
        _class = self.__class__
        result = _class.__new__(_class)
        result.__dict__.update(copy.deepcopy(self.__dict__))
        result.regenerate_id()
        return result

    def copy(self) -> "Message":
        """
        Return a copy of the Message.

        :return: a copy of Message
        """
        return self.__copy__()

    def update_message(self, message: str) -> None:
        """
        Update the message.

        :param message: message
        """
        _validate_string(message, "message")
        self._message = message
        self._mark_modified()

    def update_message_from_xml(self, xml_tree: Dict[str, Any]) -> None:
        """
        Update the message form XML tree.

        :param xml_tree: XML tree
        """
        try:
            self._message = self._build_xml_string(xml_tree)
        except Exception:
            raise MemorValidationError(INVALID_XML_TREE_MESSAGE)
        self._mark_modified()

    def update_role(self, role: Role) -> None:
        """
        Update the role.

        :param role: role
        """
        if not isinstance(role, Role):
            raise MemorValidationError(INVALID_ROLE_MESSAGE)
        self._role = role
        self._mark_modified()

    def update_tokens(self, tokens: Optional[int]) -> None:
        """
        Update the tokens.

        :param tokens: tokens
        """
        if tokens is None or _validate_non_negative_int(tokens, "tokens"):
            self._tokens = tokens
            self._mark_modified()

    @abstractmethod
    def save(self, file_path: str) -> Dict[str, Any]:
        """
        Save method.

        :param file_path: message file path
        """
        pass  # pragma: no cover

    def load(self, file_path: str) -> None:
        """
        Load method.

        :param file_path: message file path
        """
        _validate_path(file_path)
        with open(file_path, "r") as file:
            self.from_json(file.read())

    def _save_json(self, file_path: str, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Save JSON data to file.

        :param file_path: message file path
        :param data: data
        """
        result = {"status": True, "message": DATA_SAVE_SUCCESS_MESSAGE}
        try:
            with open(file_path, "w") as file:
                json.dump(data, file)
        except Exception as e:
            result["status"] = False
            result["message"] = str(e)
        return result

    @staticmethod
    @abstractmethod
    def _validate_extract_json(json_object: Union[str, Dict[str, Any]]) -> Dict[str, Any]:
        """
        Validate and extract JSON object.

        :param json_object: JSON object
        """
        pass  # pragma: no cover

    @abstractmethod
    def from_json(self, json_object: Union[str, Dict[str, Any]]) -> None:
        """
        Load attributes from the JSON object.

        :param json_object: JSON object
        """
        pass  # pragma: no cover

    @abstractmethod
    def to_json(self) -> Dict[str, Any]:
        """Convert the message to a JSON object."""
        pass  # pragma: no cover

    @abstractmethod
    def to_dict(self) -> Dict[str, Any]:
        """Convert the message to a dictionary."""
        pass  # pragma: no cover

    def get_size(self) -> int:
        """Get the size of the message in bytes."""
        json_str = json.dumps(self.to_json())
        return len(json_str.encode())

    def regenerate_id(self) -> None:
        """Regenerate ID."""
        new_id = self._id
        while new_id == self.id:
            new_id = generate_message_id()
        self._id = new_id

    @property
    def message(self) -> str:
        """Get the message."""
        return self._message

    @property
    def role(self) -> Role:
        """Get the role."""
        return self._role

    @property
    def tokens(self) -> int:
        """Get the tokens."""
        return self._tokens

    @property
    def date_created(self) -> datetime.datetime:
        """Get the creation date."""
        return self._date_created

    @property
    def date_modified(self) -> datetime.datetime:
        """Get the message object modification date."""
        return self._date_modified

    @property
    def id(self) -> str:
        """Get the message ID."""
        return self._id

    @property
    def size(self) -> int:
        """Get the size of the message in bytes."""
        return self.get_size()

    @property
    def warnings(self) -> Dict[str, Dict[str, Union[float, bool]]]:
        """Get the message warnings."""
        return copy.deepcopy(self._warnings)

    @property
    def xml_tree(self) -> Dict[str, Any]:
        """Get the XML tree."""
        return self._build_xml_tree()

    @abstractmethod
    def render(self, render_format: RenderFormat = RenderFormat.DEFAULT,
               show_warning: bool = True) -> Union[str, Dict[str, Any], List[Tuple[str, Any]]]:
        """
        Render method.

        :param render_format: render format
        :param show_warning: show warning flag
        """
        pass  # pragma: no cover

    def check_render(self) -> bool:
        """Check render."""
        try:
            _ = self.render(show_warning=False)
            return True
        except Exception:
            return False

    def estimate_tokens(self, method: TokensEstimator = TokensEstimator.DEFAULT) -> int:
        """
        Estimate the number of tokens in the message.

        :param method: token estimator method
        """
        return method(self.render(render_format=RenderFormat.STRING, show_warning=False))

    def contains_xml(self, verify: bool = False) -> bool:
        """
        Check if the message contains any XML tags.

        :param verify: verify if the XML structure is well-formed
        """
        message = self.render(render_format=RenderFormat.STRING, show_warning=False)
        wrapped = "<root>{message}</root>".format(message=message)
        pattern_result = bool(re.search(XML_PATTERN, message))
        if not verify:
            return pattern_result
        try:
            _ = SafeElementTree.fromstring(wrapped)
            return pattern_result
        except Exception:
            return False

    def _build_xml_tree(self) -> Dict[str, Any]:
        """Build XML tree."""
        wrapped = "<root>{message}</root>".format(
            message=self.render(
                render_format=RenderFormat.STRING,
                show_warning=False))
        try:
            root = SafeElementTree.fromstring(wrapped)
        except Exception:
            raise MemorValidationError(INVALID_XML_TREE_MESSAGE)
        tree = {}

        def _parse_xml_element(element: Any) -> Dict[str, Any]:
            """
            Parse a XML element.

            :param element: XML element
            """
            node = {}
            text = (element.text or "").strip()
            if text:
                node["text"] = text
            for child in element:
                child_data = _parse_xml_element(child)
                if child.tag not in node:
                    node[child.tag] = []
                node[child.tag].append(child_data)
            return node

        for child in root:
            if child.tag not in tree:
                tree[child.tag] = []
            tree[child.tag].append(_parse_xml_element(child))

        return tree

    @staticmethod
    def _build_xml_string(xml_tree: Dict[str, Any]) -> str:
        """
        Build XML string.

        :param xml_tree: XML tree
        """
        def _build_xml_element(parent: Any, structure: Dict[str, Any]) -> None:
            """
            Build a XML element.

            :param parent: parent node
            :param structure: XML tree structure
            """
            for tag, nodes in structure.items():
                for node in nodes:
                    element = ElementTree.SubElement(parent, tag)
                    text = node.get("text")
                    if text:
                        element.text = text
                    for k, v in node.items():
                        if k != "text":
                            _build_xml_element(element, {k: v})

        root = ElementTree.Element("root")
        _build_xml_element(root, xml_tree)
        return "".join(ElementTree.tostring(element, encoding="unicode") for element in root)

    def _handle_size_warning(self) -> None:
        """Size warning handler."""
        size_warning = self._warnings.get("size", {})
        if size_warning.get("enable", False):
            message_size = self.get_size()
            size_threshold = size_warning.get("threshold", None)
            if isinstance(size_threshold, (float, int)):
                if message_size > size_threshold:
                    warn(
                        MESSAGE_SIZE_WARNING.format(
                            message_id=self.id,
                            current_size=message_size,
                            threshold=size_threshold),
                        RuntimeWarning)

    def set_size_warning(self, threshold: Union[float, int]) -> None:
        """
        Set the size warning.

        :param threshold: size threshold
        """
        _validate_non_negative_float(threshold, "threshold")
        self._warnings["size"] = dict()
        self._warnings["size"]["enable"] = True
        self._warnings["size"]["threshold"] = threshold
        self._mark_modified()

    def reset_size_warning(self) -> None:
        """Reset the size warning."""
        self._warnings["size"] = dict()
        self._warnings["size"]["enable"] = False
        self._warnings["size"]["threshold"] = 0
        self._mark_modified()
