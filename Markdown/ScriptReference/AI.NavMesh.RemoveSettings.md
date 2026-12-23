---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.RemoveSettings.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.RemoveSettings.html"
source_sha256: 2f2c3ae9d5fd3976c87c85035433d03903c8893204d9553d4b883285d0686048
---

# [NavMesh](AI.NavMesh.md).RemoveSettings

## Declaration

```csharp
public static void RemoveSettings(int agentTypeID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| agentTypeID | The ID of the entry to remove. |

### Description

Removes the build settings matching the agent type ID.

If no matching settings are found or the agentTypeID is the default value 0, nothing is removed.
