---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Build.Content.BuildReferenceMap.AddMapping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Build.Content.BuildReferenceMap.AddMapping.html"
source_sha256: ccd31a55ba405ef94f0596ecf0348fbd3ff4440bf2ef407f721361a839a13c4c
---

# [BuildReferenceMap](Build.Content.BuildReferenceMap.md).AddMapping

## Declaration

```csharp
public void AddMapping(string internalFileName,
long serializationIndex,
Build.Content.ObjectIdentifier objectID,
bool overwrite);
```

### Description

Adds a mapping for a single Object to where it will be serialized out to the build.

Internal use only. See [BuildReferenceMap](Build.Content.BuildReferenceMap.md).
