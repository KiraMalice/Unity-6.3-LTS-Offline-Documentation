---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticStringMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticStringMethod.html"
source_sha256: b737cbed70c67a427220bc10f441caa34a2d18b457cb91fe9a7ed5d85da17098
---

# [AndroidJNI](AndroidJNI.md).CallStaticStringMethod

## Declaration

```csharp
public static string CallStaticStringMethod(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

This is a convenience function that calls CallStaticObjectMethod() with the same parameters, but creates a managed string from the result.  
  
Additional resources: [AndroidJNI.CallStaticObjectMethod](AndroidJNI.CallStaticObjectMethod.md).
