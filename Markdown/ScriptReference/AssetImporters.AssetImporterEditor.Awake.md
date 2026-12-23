---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor.Awake.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor.Awake.html"
source_sha256: 3463714cb2619527429677af5fad346e854bf453422504c96caeb44b7947faa4
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).Awake

## Declaration

```csharp
protected void Awake();
```

### Description

This function is called when the Editor script is started.

Awake is called as the AssetImporterEditor script starts. This happens as the editor is launched and is similar to [MonoBehaviour.Awake](MonoBehaviour.Awake.md).

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.AssetImporters;

public class ExampleScript : AssetImporterEditor
{
    protected override void Awake()
    {
        base.Awake();
        Debug.Log("Awake");
    }
}
```

OnDisable cannot be a co-routine.
