---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor.OnEnable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor.OnEnable.html"
source_sha256: d627619f9f1e9d90f85727b91ee8bef29ddb75bd5466e2401b068e4bb76154a1
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).OnEnable

## Declaration

```csharp
public void OnEnable();
```

### Description

This function is called when the object is loaded.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.AssetImporters;

public class ExampleScript : AssetImporterEditor
{
    public override void OnEnable()
    {
        base.OnEnable();
        Debug.Log("editor was enabled");
    }
}
```

OnEnable cannot be a co-routine.
