---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Renderer.GetPropertyBlock.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Renderer.GetPropertyBlock.html"
source_sha256: 2f868b86620b5fa28268977abc868c55653d26769aedfbd5afa247a2a489874e
---

# [Renderer](Renderer.md).GetPropertyBlock

## Declaration

```csharp
public void GetPropertyBlock(MaterialPropertyBlock properties);
```

## Declaration

```csharp
public void GetPropertyBlock(MaterialPropertyBlock properties,
int materialIndex);
```

### Parameters

| Parameter | Description |
| --- | --- |
| properties | Material parameters to retrieve. |
| materialIndex | The index of the Material you want to get overridden parameters from. The index ranges from 0 to Renderer.sharedMaterials.Length-1. |

### Description

Get per-Renderer or per-Material property block.

The retrieved properties are stored in the property block passed in through "properties". If no properties are set, the property block is cleared. In either case the property block you pass in is completely overwritten.  
  
If you provide a Material index, only the parameters of that Material are retrieved.  
  
 Additional resources: [MaterialPropertyBlock](MaterialPropertyBlock.md), [SetPropertyBlock](Renderer.SetPropertyBlock.md).
