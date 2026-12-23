---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIUtility.QueryStateObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIUtility.QueryStateObject.html"
source_sha256: 1be7f30a72da4147ac39decf1786fe357344d7bfa847b247d7f85571a52b1611
---

# [GUIUtility](GUIUtility.md).QueryStateObject

## Declaration

```csharp
public static object QueryStateObject(Type t,
int controlID);
```

### Description

Get an existing state object from a controlID.

This will return a recycled state object that is unique for `controlID`.
If the state object has not been created by calling [GetStateObject](GUIUtility.GetStateObject.md) then it
cannot be accessed using [QueryStateObject](GUIUtility.QueryStateObject.md). A call into [QueryStateObject](GUIUtility.QueryStateObject.md)
with the state object not created is invalid. A null may be returned, but is not
guaranteed. An exception may happen instead.  
  
Additional resources: [GUIUtility.GetStateObject](GUIUtility.GetStateObject.md).
