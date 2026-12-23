---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.ITextSelection.MoveToEndOfPreviousWord.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.ITextSelection.MoveToEndOfPreviousWord.html"
source_sha256: c7a49feffef601102a8e928abca1acbc553b1cfbba1eafc3ace4881e7912ea5b
---

# [ITextSelection](UIElements.ITextSelection.md).MoveToEndOfPreviousWord

## Declaration

```csharp
public void MoveToEndOfPreviousWord();
```

### Description

Moves the cursor to the end of the previous word.

This API uses the visualElement's style to compute the result, so calling it before the styles are computed might return an incorrect value.
