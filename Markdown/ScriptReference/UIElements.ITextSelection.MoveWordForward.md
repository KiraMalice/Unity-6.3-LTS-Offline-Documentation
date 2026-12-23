---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ITextSelection.MoveWordForward.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ITextSelection.MoveWordForward.html"
source_sha256: 13fd63140c9d1fd08c43c48b0ffd7164ad7b2a6c86ad6bea0e8d6ce939df9e50
---

# [ITextSelection](UIElements.ITextSelection.md).MoveWordForward

## Declaration

```csharp
public void MoveWordForward();
```

### Description

Moves one word forward.

The cursor moves according to the logical text indices, which might differ from their visual order on screen, especially with right-to-left text.
This API uses the visualElement's style to compute the result, so calling it before the styles are computed might return an incorrect value.
