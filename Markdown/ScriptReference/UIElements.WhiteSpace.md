---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.WhiteSpace.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.WhiteSpace.html"
source_sha256: 9c7d767ca1059c1f16a82a348d3fc2e99811e6f8bb61ffed171450727e0f7260
---

# WhiteSpace

enumeration

## Declaration

```csharp

```

### Description

Controls how whitespace and line breaks within an element's text are handled, similar to the CSS white-space property.
Unlike the CSS property, only trailing whitespaces are collapsed, and whitespaces within the text are preserved.
See [white-space](https://developer.mozilla.org/en-US/docs/Web/CSS/white-space)

Whitespaces within TextFields are not collapsed.

### Properties

| Property | Description |
| --- | --- |
| [Normal](UIElements.WhiteSpace.Normal.md) | Trailing sequences of whitespace are collapsed into a single whitespace. Text will wrap when necessary. This is the default behavior. |
| [NoWrap](UIElements.WhiteSpace.NoWrap.md) | Trailing sequences of whitespace are collapsed into a single whitespace. Text will never wrap to the next line. |
| [Pre](UIElements.WhiteSpace.Pre.md) | Whitespace is preserved. Text will only wrap on line breaks. |
| [PreWrap](UIElements.WhiteSpace.PreWrap.md) | Whitespace is preserved. Text will wrap when necessary. |
