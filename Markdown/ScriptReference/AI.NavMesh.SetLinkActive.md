---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AI.NavMesh.SetLinkActive.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AI.NavMesh.SetLinkActive.html"
source_sha256: 9db02f6adbb8a260a701ca1d6daf4ffe9d9b44e82bb2aba54e7e481b7aac1d73
---

# [NavMesh](AI.NavMesh.md).SetLinkActive

## Declaration

```csharp
public static void SetLinkActive(AI.NavMeshLinkInstance handle,
bool value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| handle | The link instance whose active state to modify. |
| value | Whether agents can plan paths through, and traverse, the link. When the value is true, agents can plan paths through, and traverse, the link. Otherwise, no paths can use the link instance. |

### Description

Activates or deactivates the link instance. An active link instance can be traversed by agents and used to plan paths, but a deactivated link cannot.

This method changes the state of the link instance immediately. Any path that you [calculate](AI.NavMesh.CalculatePath.md) afterwards takes into account the new state of the link. When you disable the link instance any paths that have already been calculated through it get a [status](AI.NavMeshPath-status.md) value of [invalid](AI.NavMeshPathStatus.PathInvalid.md).  
You can call this method at any time to deactivate the link and prevent agents from moving through a section of the game level, for example through a door that connects two rooms. Conversely, you can activate the link and allow the agents to move between the respective game level sections.  
Deactivated links remain connected to the NavMesh surfaces and they do not need to find the connection points again when they are reactivated.  
Any link instance created with the [AddLink](AI.NavMesh.AddLink.md) method is active by default.  
  
This method is available as of 2023.2.  
  
Additional resources: [IsLinkActive](AI.NavMesh.IsLinkActive.md).
