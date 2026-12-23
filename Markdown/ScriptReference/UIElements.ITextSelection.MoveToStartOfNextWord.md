---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ITextSelection.MoveToStartOfNextWord.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ITextSelection.MoveToStartOfNextWord.html"
source_sha256: 2e3b3a851340a4f2334750d6d844d7f2a6a9e395733d5bdc8de299136411bd91
---

# [ITextSelection](UIElements.ITextSelection.md).MoveToStartOfNextWord

## Declaration

```csharp
public void MoveToStartOfNextWord();
```

### Description

Moves the cursor to the start of the next word.

The cursor moves according to the logical text indices, which might differ from their visual order on screen, especially with right-to-left text.
This API uses the visualElement's style to compute the result, so calling it before the styles are computed might return an incorrect value.
