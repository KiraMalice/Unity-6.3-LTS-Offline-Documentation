---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/MonoImporter.GetExecutionOrder.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/MonoImporter.GetExecutionOrder.html"
source_sha256: fad8ecc025de61fe0d0aebd5b0c3bf84460f089a084e6dc475cca0452c611911
---

# [MonoImporter](MonoImporter.md).GetExecutionOrder

## Declaration

```csharp
public static int GetExecutionOrder(MonoScript script);
```

### Parameters

| Parameter | Description |
| --- | --- |
| script | The script to retrieve the execution order for. |

### Returns

**int**
Returns the execution order for the given [MonoScript](MonoScript.md).

### Description

Gets the execution order for a [MonoScript](MonoScript.md).

This is the same execution order that the [Script Execution Order Settings](../Manual/class-MonoManager.md) window displays.  
  
The default execution order for scripts is 0.  
  
Additional resources: [MonoImporter.SetExecutionOrder](MonoImporter.SetExecutionOrder.md).

```csharp
using UnityEngine;
using UnityEditor;

class Example
{
    [MenuItem("Examples/Get Execution Order for a Script")]
    public static void GetExecutionOrderForAScript()
    {
        var assetPath = "Assets/MyMonoBehaviour.cs";
        var monoImporter = AssetImporter.GetAtPath(assetPath) as MonoImporter;
        var executionOrder = MonoImporter.GetExecutionOrder(monoImporter.GetScript());

        Debug.Log($"Execution order for {monoImporter.assetPath} is {executionOrder}");
    }
}
```
