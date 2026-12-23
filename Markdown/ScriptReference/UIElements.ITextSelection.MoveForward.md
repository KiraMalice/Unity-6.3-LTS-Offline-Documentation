---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ITextSelection.MoveForward.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ITextSelection.MoveForward.html"
source_sha256: c6cef4d825d8c5a414e3c7f4dc2926a9c739fc5051a5479790b5c2ba39b17979
---

# [ITextSelection](UIElements.ITextSelection.md).MoveForward

## Declaration

```csharp
public void MoveForward();
```

### Description

Moves the cursor forward by one character.

The cursor moves according to the logical text indices, which might differ from their visual order on screen, especially with right-to-left text.
This API uses the visualElement's style to compute the result, so calling it before the styles are computed might return an incorrect value.
