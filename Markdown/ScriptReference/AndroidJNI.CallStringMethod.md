---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStringMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStringMethod.html"
source_sha256: 4207c1c76ecf2c0ad793c157bd22b1ddb24889907b79e1ca7bce5074ffed9bb4
---

# [AndroidJNI](AndroidJNI.md).CallStringMethod

## Declaration

```csharp
public static string CallStringMethod(IntPtr obj,
IntPtr methodID,
jvalue[] args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

This is a convenience function that calls CallObjectMethod() with the same parameters, but creates a managed string from the result.  
  
Additional resources: [AndroidJNI.CallObjectMethod](AndroidJNI.CallObjectMethod.md).
