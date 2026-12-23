---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ITextSelection.GetCursorPositionFromStringIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ITextSelection.GetCursorPositionFromStringIndex.html"
source_sha256: 48f5a2b72b9f60245322ac47d452995cbf4440e26e0b73f63c635469b4c5f3ff
---

# [ITextSelection](UIElements.ITextSelection.md).GetCursorPositionFromStringIndex

## Declaration

```csharp
public Vector2 GetCursorPositionFromStringIndex(int stringIndex);
```

### Description

The position inside the element's content box where the text cursor would be if it were at the selected index.

The position is on the bottom-left corner of the character at the specified logical index. Index `0` corresponds to the position just before the first character, and for a string of length `n`, index `n` is just after the last character.
This API uses the visualElement's style to compute the result, so calling it before the styles are computed might return an incorrect value.
