---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetImporters.AssetImporterEditor.OnDisable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetImporters.AssetImporterEditor.OnDisable.html"
source_sha256: 6d9f3ea90fe3724a52cd2e63e4b2ece7cf0305fbb0bb430001b9dd74248457df
---

# [AssetImporterEditor](AssetImporters.AssetImporterEditor.md).OnDisable

## Declaration

```csharp
public void OnDisable();
```

### Description

This function is called when the editor object goes out of scope.

This is also called when the editor is destroyed and can be used for any cleanup code.
When scripts are reloaded after compilation has finished, OnDisable will be called, followed by an OnEnable after the script has been loaded.

```csharp
using UnityEngine;
using UnityEditor;
using UnityEditor.AssetImporters;

public class ExampleScript : AssetImporterEditor
{
    public override void OnDisable()
    {
        base.OnDisable();
        Debug.Log("editor was removed");
    }
}
```

OnDisable cannot be a co-routine.
