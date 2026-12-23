---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Editor.DrawPreview.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Editor.DrawPreview.html"
source_sha256: 2e9d5a212e3c5bd9eb1b4d7fcec7735189b85e7058cf93bc1340bf815153b5bb
---

# [Editor](Editor.md).DrawPreview

## Declaration

```csharp
public void DrawPreview(Rect previewArea);
```

### Parameters

| Parameter | Description |
| --- | --- |
| previewArea | The available area to draw the preview. |

### Description

The first entry point for Preview Drawing.

Draws a grid of previews if there are multiple targets available. Override this method if you want to customize this behaviour.
