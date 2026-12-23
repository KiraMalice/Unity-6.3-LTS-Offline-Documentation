---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.ExternalCall.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.ExternalCall.html"
source_sha256: 479c7d81b40f9ec9ad9e4d96b6c63c80870f2a84c41de223933cc57f6e1262e0
---

**Method group is Obsolete**

# [Application](Application.md).ExternalCall

## Declaration

```csharp
Obsolete 


public static void ExternalCall(string functionName,
params object[] args);
```

### Parameters

| Parameter | Description |
| --- | --- |
| functionName | Name of the function to call. |
| args | Array of arguments passed in the call. |

### Description

Calls a function in the web page that contains the WebGL Player.

`ExternalCall` calls `functionName` in the web page containing the WebGL player, passing the given arguments to it. Supported argument types are the
primitive types (`string`, `int`, `float`, /char/) and arrays of such types. Any other objects
are converted to `string` using `ToString` and passed as `string`s.  
  
This functionality is now obsolete. See [Interacting with Browser scripting](../Manual/webgl-interactingwithbrowserscripting.md) for alternatives.  
  
Additional resources: Application.ExternalEval.
