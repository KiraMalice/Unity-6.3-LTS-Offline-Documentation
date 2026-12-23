---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SparseTexture-isCreated.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SparseTexture-isCreated.html"
source_sha256: d978d72de049c6e3122c3d93ab90dd9a2300cbe7a2ce9a2aaca4d68d62a5bfd1
---

# [SparseTexture](SparseTexture.md).isCreated

## Declaration

```csharp
public bool isCreated;
```

### Description

Is the sparse texture actually created? (Read Only)

Sparse texture contents can become "lost", mostly on graphics device change or active color space switch.
When that happens, isCreated will start returning false - meaning you should recreate all the needed
tiles again.  
  
Additional resources: [SparseTexture](SparseTexture.md).
