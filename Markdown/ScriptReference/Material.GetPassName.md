---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Material.GetPassName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Material.GetPassName.html"
source_sha256: 1a9edc602d5602b6fbf1b297b847d9cfb13e7b7b038abc0ecbf7d5d80db25f01
---

# [Material](Material.md).GetPassName

[Switch to Manual](../Manual/class-Material.md "Go to Material Component in the Manual")

## Declaration

```csharp
public string GetPassName(int pass);
```

### Description

Returns the name of the shader pass at index `pass`.

Returns the name of the shader pass at index `pass`. It will return an empty string if the pass does not exist.  
  
Additional resources: [FindPass](Material.FindPass.md).
