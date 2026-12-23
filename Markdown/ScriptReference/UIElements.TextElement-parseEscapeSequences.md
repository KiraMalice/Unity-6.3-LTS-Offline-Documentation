---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextElement-parseEscapeSequences.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextElement-parseEscapeSequences.html"
source_sha256: 7edb00a9d02ec1b25639d81bdedb1242bcf53818b65a9114eeaaa83209b6ad68
---

# [TextElement](UIElements.TextElement.md).parseEscapeSequences

## Declaration

```csharp
public bool parseEscapeSequences;
```

### Description

Determines how escape sequences are displayed.
When set to `true`, escape sequences (such as `\n`, `\t`)
are parsed and transformed into their corresponding characters. For example,
'\n' will insert a new line.
When set to `false`, escape sequences are displayed as raw text
(for example, `\n` is shown as the characters '\' followed by 'n').
