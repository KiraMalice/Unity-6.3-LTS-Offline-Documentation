---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ResourceRequest-asset.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ResourceRequest-asset.html"
source_sha256: d510e78f15f8134eba9b822b9dc55427de84b39fb94551abdb04a572a1c5e9e1
---

# [ResourceRequest](ResourceRequest.md).asset

## Declaration

```csharp
public Object asset;
```

### Description

Asset object being loaded (Read Only).

Note that accessing asset before [AsyncOperation.isDone](AsyncOperation-isDone.md) is true will stall the loading process.
