---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.RuntimePanelUtils.SetTextureDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.RuntimePanelUtils.SetTextureDirty.html"
source_sha256: afe7748af197c85f46470e12d1ce022273c3c59fcc4cb3ed4b5189c64117b8b8
---

# [RuntimePanelUtils](UIElements.RuntimePanelUtils.md).SetTextureDirty

## Declaration

```csharp
public static void SetTextureDirty(UIElements.IPanel panel,
Texture2D texture);
```

### Parameters

| Parameter | Description |
| --- | --- |
| panel | The current panel |
| texture | The texture whose content has changed. |

### Description

Notifies the dynamic atlas of the panel that the content of the provided texture has changed. If the dynamic
atlas contains the texture, it will update it.
