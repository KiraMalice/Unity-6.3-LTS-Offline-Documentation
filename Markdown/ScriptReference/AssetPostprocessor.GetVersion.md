---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetPostprocessor.GetVersion.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetPostprocessor.GetVersion.html"
source_sha256: 54aae61c9eed85ec3527504dcb6021f57eb100421c8a61c0dbe7d50aaf0dc14d
---

# [AssetPostprocessor](AssetPostprocessor.md).GetVersion

## Declaration

```csharp
public uint GetVersion();
```

### Description

Returns the version of the asset postprocessor.

As the script is recompiled, if a version change is detected, the assets associated with this asset postprocessor will be reimported.  
  
**Important:** If you change the code of an AssetPostprocessor, you should default to incrementing its version number using GetVersion. For example, when there is a change to the output the AssetPostprocessor produces or the input dependencies it declares. For more information, refer to [Importer Consistency](../Manual/ImporterConsistency.md).

```csharp
using UnityEngine;
using UnityEditor;

public class Example : AssetPostprocessor
{    
    // Increment the version number, when the AssetPostprocessors code/behavior is changed
    static readonly uint k_Version = 0;

    public override uint GetVersion() 
    { 
        return k_Version; 
    }
}
```
