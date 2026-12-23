---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Event.GetTypeForControl.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Event.GetTypeForControl.html"
source_sha256: a992d73768ff3db3eaaa54bd4aab3796a9bdac652fb801fdcd0c38d081320115
---

# [Event](Event.md).GetTypeForControl

## Declaration

```csharp
public EventType GetTypeForControl(int controlID);
```

### Parameters

| Parameter | Description |
| --- | --- |
| controlID | The ID of the control you are querying from. |

### Description

Get a filtered event type for a given control ID.

This function is used to implement mouse locking and keyboard focus.
The controlID can be obtained from GUIUtility.GetControlID().  
  
Additional resources: [EventType](EventType.md) for the list of possible values.
