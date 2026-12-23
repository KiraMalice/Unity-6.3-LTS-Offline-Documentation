---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ITextSelection.MoveWordBackward.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ITextSelection.MoveWordBackward.html"
source_sha256: 1c10edf60760ca1817d893a3ccce7cd148eb94322e9fb09c1dd61db1c88a70df
---

# [ITextSelection](UIElements.ITextSelection.md).MoveWordBackward

## Declaration

```csharp
public void MoveWordBackward();
```

### Description

Moves one word backward.

The cursor moves according to the logical text indices, which might differ from their visual order on screen, especially with right-to-left text.
This API uses the visualElement's style to compute the result, so calling it before the styles are computed might return an incorrect value.
