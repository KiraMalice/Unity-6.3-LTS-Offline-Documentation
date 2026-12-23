---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.GetSettingsNameFromID.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.GetSettingsNameFromID.html"
source_sha256: c7a14634169749323fbbcaa173ceeed88de44d48504ea91998eb296562ad3df6
---

# [NavMesh](AI.NavMesh.md).GetSettingsNameFromID

## Declaration

```csharp
public static string GetSettingsNameFromID(int agentTypeID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| agentTypeID | The ID to look for. |

### Returns

**string**
The name associated with the ID found.

### Description

Returns the name associated with the NavMesh build settings matching the provided agent type ID.

If no settings are found, the result is an empty string.
