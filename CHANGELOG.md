# Changelog
All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](http://keepachangelog.com/en/1.0.0/)
and this project adheres to [Semantic Versioning](http://semver.org/spec/v2.0.0.html).

## [Unreleased]
## [1.5] - 2027-01-01
### Added
- `Reasoning` class
- `ReasoningSegment` class
- `Response` class `reasoning` property
### Changed
- `README.md` updated
- `Python 3.15` added to `test.yml`
- Build system modified
- Test system modified
- Selected response bug fixed
- `Message` class shallow copy bug fixed
- `Message` class `_save_json` method modified
- `Prompt` class `remove_response` method modified
- `Prompt` class `clear_responses` method modified
- `Prompt` class `select_response` method modified
- `Prompt` class `update_responses` method modified
- `Prompt` class `render` method modified
- `Session` class `get_message_by_id` method modified
- `Session` class `from_dataframe` method modified
- `Session` class `save` method modified
- `PromptTemplate` class `save` method modified
- Programming languages keywords modified
- Token estimator modified
## [1.4] - 2026-10-05
### Added
- Z.AI models
- Moonshot AI models
- `_build_context` method
- `FinishReason` enum
- `Response` class `finish_reason` property
- `Response` class `update_finish_reason` method
- `Response` class `seed` property
- `Response` class `update_seed` method
- `_validate_int` function
### Changed
- `Prompt` class typing bugs fixed
- `Response` class typing bugs fixed
- `Session` class typing bugs fixed
- `PromptTemplate` class typing bugs fixed
- OpenAI models updated
- Google models updated
- LG-AI models updated
- Anthropic models updated
- Meta models updated
- Qwen models updated
- `_validate_pos_int` function renamed to `_validate_non_negative_int`
- `_validate_pos_float` function renamed to `_validate_non_negative_float`
- `INVALID_POSINT_VALUE_MESSAGE` renamed to `INVALID_NON_NEGATIVE_INT_VALUE_MESSAGE` and message text updated
- `INVALID_POSFLOAT_VALUE_MESSAGE` renamed to `INVALID_NON_NEGATIVE_FLOAT_VALUE_MESSAGE` and message text updated
- Validation system modified
## [1.3] - 2026-07-28
### Added
- `Session` class `enable_all_messages` method
- `Session` class `disable_all_messages` method
- `PromptTemplate` class `variables` property
- `PromptTemplate` class `get_missing_variables` method
- `PromptTemplate` class `check_render` method
### Changed
- `Session` class `enable_message` method modified
- `Session` class `disable_message` method modified
- `Session` class `mask_message` method modified
- `Session` class `unmask_message` method modified
- `Prompt` class `update_template` method modified
- `PromptTemplate` class `to_dict` method modified
- `PromptTemplate` class `render` method modified
- `engine` parameter added to `from_content_file` method
- Test system modified
- `Response` class `date` bug fixed
## [1.2] - 2026-06-15
### Added
- `TemplateEngine` enum
- `MemorError` class
- `PromptTemplate` class `render` method
- `PromptTemplate` class `from_content_file` method
- `PromptTemplate` class `update_engine` method
- `PromptTemplate` class `engine` property
- `Prompt` class `clear_responses` method
### Changed
- `engine` parameter added to `PromptTemplate` class
- `Prompt` class `render` method updated
- `Prompt` class `save` method updated
- `Response` class `save` method updated
- `LLMModel` structure updated
- `LLMModel` type changed
- Session list contamination bug fixed
- Prompt list contamination bug fixed
- `README.md` updated
- Test system modified
- Dependencies structure modified
## [1.1] - 2025-12-23
### Added
- `Session` class `to_dataframe` method
- `Session` class `from_dataframe` method
- `Session` class `reset_render_counter` method
- `xml_usage.py` example
- `dataframe_usage` example
### Changed
- `LLMModel` enum updated
- Test system modified
- `README.md` updated
## [1.0] - 2025-11-17
### Added
- `Response` class `xml_tree` property
- `Prompt` class `xml_tree` property
- `Response` class `update_message_from_xml` method
- `Prompt` class `update_message_from_xml` method
### Changed
- `README.md` updated
- `LLMModel` enum updated
- `verify` parameter added to `contains_xml` method
- Warning bug fixed
- Test system modified
## [0.9] - 2025-10-22
### Added
- `Prompt` class `contains_xml` method
- `Response` class `contains_xml` method
- `Prompt` class size warning
- `Response` class size warning
- `Session` class size warning
- `Response` class `warnings` property
- `Prompt` class `warnings` property
- `Session` class `warnings` property
### Changed
- `README.md` updated
- `LLMModel` enum updated
- `None` value update bug fixed
- `show_warning` parameter added to `render` method
- `Python 3.14` added to `test.yml`
- Test system modified
- Typing modified
## [0.8] - 2025-07-21
### Added
- Logo
- `Response` class `top_k` property
- `Response` class `top_p` property
- `Response` class `gpu` property
### Changed
- `AI_STUDIO` render format modified
- `LLMModel` enum updated
- Model load bug fixed
- Test system modified
- `README.md` updated
- `_validate_pos_float` now validates `int` values
- `_validate_probability` now validates `int` values
- `None` value validation bug fixed
## [0.7] - 2025-06-25
### Added
- `Message` abstract class
- `Session` class `_validate_extract_json` method
- `Response` class `_validate_extract_json` method
- `Prompt` class `_validate_extract_json` method
- `PromptTemplate` class `_validate_extract_json` method
- `Session` class `search` method
- `Session` class `get_size` method
- `Response` class `get_size` method
- `Prompt` class `get_size` method
- `PromptTemplate` class `get_size` method
- `Session` class `size` attribute
- `Response` class `size` attribute
- `Prompt` class `size` attribute
- `PromptTemplate` class `size` attribute
- `examples` directory
### Changed
- Validation bug fixed in `update_messages` method in `Session` class
- Validation bug fixed in `from_json` method in `PromptTemplate`, `Response`, `Prompt`, and `Session` classes
- `AI_STUDIO` render format modified
- `Session` class messages status bug fixed
- Test system modified
- `README.md` updated
## [0.6] - 2025-05-05
### Added
- `Response` class `id` property
- `Prompt` class `id` property
- `Response` class `regenerate_id` method
- `Prompt` class `regenerate_id` method
- `Session` class `render_counter` method
- `Session` class `remove_message_by_index` and `remove_message_by_id` methods
- `Session` class `get_message_by_index`, `get_message_by_id` and `get_message` methods
- `LLMModel` enum
- `AI_STUDIO` render format
### Changed
- Test system modified
- Modification handling centralized via `_mark_modified` method
- `Session` class `remove_message` method modified
## [0.5] - 2025-04-16
### Added
- `Session` class `check_render` method
- `Session` class `clear_messages` method
- `Prompt` class `check_render` method
- `Session` class `estimate_tokens` method
- `Prompt` class `estimate_tokens` method
- `Response` class `estimate_tokens` method
- `universal_tokens_estimator` function
- `openai_tokens_estimator_gpt_3_5` function
- `openai_tokens_estimator_gpt_4` function
### Changed
- `init_check` parameter added to `Prompt` class
- `init_check` parameter added to `Session` class
- Test system modified
- `Python 3.6` support dropped
- `README.md` updated
## [0.4] - 2025-03-17
### Added
- `Session` class `__contains__` method
- `Session` class `__getitem__` method
- `Session` class `mask_message` method
- `Session` class `unmask_message` method
- `Session` class `masks` attribute
- `Response` class `__len__` method
- `Prompt` class `__len__` method
### Changed
- `inference_time` parameter added to `Response` class
- `README.md` updated
- Test system modified
- Python typing features added to all modules
- `Prompt` class default values updated
- `Response` class default values updated
## [0.3] - 2025-03-08
### Added
- `Session` class `__len__` method
- `Session` class `__iter__` method
- `Session` class `__add__` and `__radd__` methods
### Changed
- `tokens` parameter added to `Prompt` class
- `tokens` parameter added to `Response` class
- `tokens` parameter added to preset templates
- `Prompt` class modified
- `Response` class modified
- `PromptTemplate` class modified
## [0.2] - 2025-03-01
### Added
- `Session` class
### Changed
- `Prompt` class modified
- `Response` class modified
- `PromptTemplate` class modified
- `README.md` updated
- Test system modified
## [0.1] - 2025-02-12
### Added
- `Prompt` class
- `Response` class
- `PromptTemplate` class
- `PresetPromptTemplate` class


[Unreleased]: https://github.com/openscilab/memor/compare/v1.5...dev
[1.5]: https://github.com/openscilab/memor/compare/v1.4...v1.5
[1.4]: https://github.com/openscilab/memor/compare/v1.3...v1.4
[1.3]: https://github.com/openscilab/memor/compare/v1.2...v1.3
[1.2]: https://github.com/openscilab/memor/compare/v1.1...v1.2
[1.1]: https://github.com/openscilab/memor/compare/v1.0...v1.1
[1.0]: https://github.com/openscilab/memor/compare/v0.9...v1.0
[0.9]: https://github.com/openscilab/memor/compare/v0.8...v0.9
[0.8]: https://github.com/openscilab/memor/compare/v0.7...v0.8
[0.7]: https://github.com/openscilab/memor/compare/v0.6...v0.7
[0.6]: https://github.com/openscilab/memor/compare/v0.5...v0.6
[0.5]: https://github.com/openscilab/memor/compare/v0.4...v0.5
[0.4]: https://github.com/openscilab/memor/compare/v0.3...v0.4
[0.3]: https://github.com/openscilab/memor/compare/v0.2...v0.3
[0.2]: https://github.com/openscilab/memor/compare/v0.1...v0.2
[0.1]: https://github.com/openscilab/memor/compare/6594313...v0.1