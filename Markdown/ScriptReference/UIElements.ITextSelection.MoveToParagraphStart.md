---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ITextSelection.MoveToParagraphStart.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ITextSelection.MoveToParagraphStart.html"
source_sha256: 79e7db46204fd82d15ae8bcc9534c4787e6e493ee8e2e4b9844b5ea6afccb8b1
---

# [ITextSelection](UIElements.ITextSelection.md).MoveToParagraphStart

## Declaration

```csharp
public void MoveToParagraphStart();
```

### Description

Moves the cursor to the start of the current paragraph.

This method looks for a line-breaking character and ignores word wrapping when determining the end of the paragraph.
This API uses the visualElement's style to compute the result, so calling it before the styles are computed might return an incorrect value.
