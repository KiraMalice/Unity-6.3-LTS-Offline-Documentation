---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoImporter.SetExecutionOrder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoImporter.SetExecutionOrder.html"
source_sha256: 8f619fadc9e6f2759f4a0ec346e50cba3154345f96d4b629846a8e61c4153f7d
---

# [MonoImporter](MonoImporter.md).SetExecutionOrder

## Declaration

```csharp
public static void SetExecutionOrder(MonoScript script,
int order);
```

### Parameters

| Parameter | Description |
| --- | --- |
| script | The script to set the execution order for. |
| order | The execution order for the given [MonoScript](MonoScript.md). |

### Description

Sets the execution order for a [MonoScript](MonoScript.md). This method forces Unity to reimport the [MonoImporter](MonoImporter.md) for the target script.

This is the same execution order that the [Script Execution Order Settings](../Manual/class-MonoManager.md) window displays.  
  
The default execution order for scripts is 0.  
  
Additional resources: [MonoImporter.GetExecutionOrder](MonoImporter.GetExecutionOrder.md).

```csharp
using UnityEngine;
using UnityEditor;

class Example
{
    [MenuItem("Examples/Set Execution Order for a Script")]
    public static void SetExecutionOrderForAScript()
    {
        var assetPath = "Assets/MyMonoBehaviour.cs";
        var monoImporter = AssetImporter.GetAtPath(assetPath) as MonoImporter;

        MonoImporter.SetExecutionOrder(monoImporter.GetScript(), 100);
    }
}
```
