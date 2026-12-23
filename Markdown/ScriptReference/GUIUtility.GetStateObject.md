---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GUIUtility.GetStateObject.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GUIUtility.GetStateObject.html"
source_sha256: d843d0614427f3a483e1976989af963dac944f49a64d7f8583411b792f527e67
---

# [GUIUtility](GUIUtility.md).GetStateObject

## Declaration

```csharp
public static object GetStateObject(Type t,
int controlID);
```

### Description

Get a state object from a controlID.

This will return a recycled state object that is unique for `controlID`.
If there is no state object then a new one will be created and hooked up to the `controlID`.  
  
On the first call into [GetStateObject](GUIUtility.GetStateObject.md) a new state object will be created.
The `controlID` uniquely refers to this object. On subsequent calls the stored object will be returned.  
  
Additional resources: [GUIUtility.QueryStateObject](GUIUtility.QueryStateObject.md).
