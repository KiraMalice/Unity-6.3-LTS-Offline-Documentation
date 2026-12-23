---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ITextSelection.MoveBackward.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ITextSelection.MoveBackward.html"
source_sha256: b7865011d59aee9709dc7b11201808d451e7676942a55ec26af9dee94678ba4d
---

# [ITextSelection](UIElements.ITextSelection.md).MoveBackward

## Declaration

```csharp
public void MoveBackward();
```

### Description

Moves the cursor backward by one character.

The cursor moves according to the logical text indices, which might differ from their visual order on screen, especially with right-to-left text.
This API uses the visualElement's style to compute the result, so calling it before the styles are computed might return an incorrect value.
