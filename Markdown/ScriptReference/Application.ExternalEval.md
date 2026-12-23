---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application.ExternalEval.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application.ExternalEval.html"
source_sha256: 02d2779caa23434b7b57db8d9106dccbb6e92c202d9fab77d915810bf8af7140
---

**Method group is Obsolete**

# [Application](Application.md).ExternalEval

## Declaration

```csharp
Obsolete 


public static void ExternalEval(string script);
```

### Parameters

| Parameter | Description |
| --- | --- |
| script | The Javascript function to call. |

### Description

Execution of a script function in the contained web page.

The HTML Javascript host page can have functions executed.
The [ExternalEval](Application.ExternalEval.md) function specifies which function should be executed.  
  
This functionality is now obsolete. For alternative approaches, refer to [Interaction with browser scripting](../Manual/webgl-interactingwithbrowserscripting.md).

**Note:** The Web Player is obsolete.  
  
Additional resources: Application.ExternalCall.
