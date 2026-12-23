---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Events.UnityEventBase.GetValidMethodInfo.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Events.UnityEventBase.GetValidMethodInfo.html"
source_sha256: 9d5768cc3a7c176dbbc45d105e5288ed2dceb39d526f837f95f28e265f67958e
---

# [UnityEventBase](Events.UnityEventBase.md).GetValidMethodInfo

## Declaration

```csharp
public static Profiling.FrameDataView.MethodInfo GetValidMethodInfo(object obj,
string functionName,
Type[] argumentTypes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| obj | Object to search for the method. |
| functionName | Function name to search for. |
| argumentTypes | Argument types for the function. |

### Description

Given an object, function name, and a list of argument types; find the method that matches.

---

## Declaration

```csharp
public static Profiling.FrameDataView.MethodInfo GetValidMethodInfo(Type objectType,
string functionName,
Type[] argumentTypes);
```

### Parameters

| Parameter | Description |
| --- | --- |
| objectType | Object type to search for the method. |
| functionName | Function name to search for. |
| argumentTypes | Argument types for the function. |

### Description

Given an object type, function name, and a list of argument types; find the method that matches.
