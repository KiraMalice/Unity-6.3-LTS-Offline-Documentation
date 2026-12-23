---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectPreview.DrawPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectPreview.DrawPreview.html"
source_sha256: 59d12b0563653bda7e4b179cc687809c0370bb0fa1de6e0583994a02ba22872d
---

# [ObjectPreview](ObjectPreview.md).DrawPreview

## Declaration

```csharp
public void DrawPreview(Rect previewArea);
```

### Parameters

| Parameter | Description |
| --- | --- |
| previewArea | The available area to draw the preview. |

### Description

This is the first entry point for Preview Drawing.

The default implementation will draw a grid of previews if there are multiple targets available. Override this method if you want to change this behaviour.
