---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/EditorSettings-cacheServerNamespacePrefix.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/EditorSettings-cacheServerNamespacePrefix.html"
source_sha256: 5c0e0bf2bdd515711ad6c92a912fb1240914e7f86fcf643f70201cb43303e854
---

# [EditorSettings](EditorSettings.md).cacheServerNamespacePrefix

## Declaration

```csharp
public static string cacheServerNamespacePrefix;
```

### Description

Sets the namespace prefix to use for the cache server.

Each entry on the cache server is stored using a namespace/key/value tuple. The namespace can be used for grouping cached results together. This will minimize the the risk of hashing clashes as well as provide more speed during lookup. This setting is project wide.
