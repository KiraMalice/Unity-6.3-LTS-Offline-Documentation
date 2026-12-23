---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.TextElement-isElided.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.TextElement-isElided.html"
source_sha256: b23087a52916dee713cd5a704b7e36d1e858b49bcb7ed5757632a409eb7728cb
---

# [TextElement](UIElements.TextElement.md).isElided

## Declaration

```csharp
public bool isElided;
```

### Description

Returns true if text is elided, false otherwise.

Text is elided when the element that contains it is not large enough to display the full text, and has the following style property settings.  
  
 overflow: Overflow.Hidden
whiteSpace: WhiteSpace.NoWrap
textOverflow: TextOverflow.Ellipsis  
  
 The text Element hides elided text, and displays an ellipsis ('...') to indicate that there is hidden overflow content.
