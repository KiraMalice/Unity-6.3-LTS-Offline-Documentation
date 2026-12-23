---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ModelImporter-strictVertexDataChecks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ModelImporter-strictVertexDataChecks.html"
source_sha256: a13c643844dd05de5e11634e3a41d961c16b4c2e2738a4fc56a9d5a619cd3f63
---

# [ModelImporter](ModelImporter.md).strictVertexDataChecks

## Declaration

```csharp
public bool strictVertexDataChecks;
```

### Description

Enables strict checks on imported vertex data.

When enabled, checks are performed on the imported vertex data. When invalid data is found, it is discarded and a warning message is logged in the console. This may result in missing vertex data but ensures that results are consistent and can prevent crashes during imports. Checks involve a performance penalty and are disabled by default.
