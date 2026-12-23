---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ITextSelection.MoveToParagraphEnd.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ITextSelection.MoveToParagraphEnd.html"
source_sha256: 4887473d39ec3385d8123d16e1e618d40b30ed3bb162b2d644552fbb150beb8d
---

# [ITextSelection](UIElements.ITextSelection.md).MoveToParagraphEnd

## Declaration

```csharp
public void MoveToParagraphEnd();
```

### Description

Moves the cursor to the end of the current paragraph.

This method looks for a line-breaking character and ignores word wrapping when determining the end of the paragraph.
This API uses the visualElement's style to compute the result, so calling it before the styles are computed might return an incorrect value.
