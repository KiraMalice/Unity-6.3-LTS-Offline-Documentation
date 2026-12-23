---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Highlighter.HighlightIdentifier.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Highlighter.HighlightIdentifier.html"
source_sha256: 7d660264c4a35f491392274e926f4352097b0746f25cab8d16487ab596397b39
---

# [Highlighter](Highlighter.md).HighlightIdentifier

## Declaration

```csharp
public static void HighlightIdentifier(Rect position,
string identifier);
```

### Parameters

| Parameter | Description |
| --- | --- |
| position | The position to make highlightable. |
| identifier | The identifier text of the rect. |

### Description

Call this method to create an identifiable rect that the Highlighter can find.

If you want a custom rect in an EditorWindow or custom Editor to be highlightable, you can call this method to specify the rect and the identifier text for that rect. That will make it possible for the Highlighter to highlight the rect.
