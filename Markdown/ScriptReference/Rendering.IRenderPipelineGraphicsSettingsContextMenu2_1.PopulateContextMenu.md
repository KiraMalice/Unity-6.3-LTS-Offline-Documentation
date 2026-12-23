---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.IRenderPipelineGraphicsSettingsContextMenu2_1.PopulateContextMenu.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.IRenderPipelineGraphicsSettingsContextMenu2_1.PopulateContextMenu.html"
source_sha256: d52dd2a1fd0e9880a58736818565ad42db07bfb627de0d00893f60d3c370e7b6
---

# [IRenderPipelineGraphicsSettingsContextMenu2<T0>](Rendering.IRenderPipelineGraphicsSettingsContextMenu2_1.md).PopulateContextMenu(T0 setting, SerializedProperty property, ref GenericDropdownMenu menu)

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| setting | The [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md) that the contextual menu changed. Its type matches the generic type used in the interface. |
| property | The [SerializedProperty](SerializedProperty.md) targeting the drawn [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md). |
| menu | The [GenericMenu](GenericMenu.md) being constructed, to be amended with some custom commands. |

### Description

Populate a context menu with custom methods for your [IRenderPipelineGraphicsSettings](Rendering.IRenderPipelineGraphicsSettings.md).
