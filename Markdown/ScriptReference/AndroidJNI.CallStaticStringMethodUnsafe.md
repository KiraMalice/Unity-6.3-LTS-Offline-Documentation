---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticStringMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticStringMethodUnsafe.html"
source_sha256: 107063dce664a5eadaed82ea95c797eadc8ba1a116c836b91e4d0f0fbebe024d
---

# [AndroidJNI](AndroidJNI.md).CallStaticStringMethodUnsafe

## Declaration

```csharp
public static string CallStaticStringMethodUnsafe(IntPtr clazz,
IntPtr methodID,
jvalue* args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

This is a convenience function that calls CallStaticObjectMethod() with the same parameters, but creates a managed string from the result.  
  
Additional resources: [AndroidJNI.CallStaticObjectMethodUnsafe](AndroidJNI.CallStaticObjectMethodUnsafe.md).
