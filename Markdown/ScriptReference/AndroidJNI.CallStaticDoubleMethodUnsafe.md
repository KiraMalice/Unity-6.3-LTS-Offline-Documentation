---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticDoubleMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticDoubleMethodUnsafe.html"
source_sha256: 98ccebdce69af208a7c021528955605638464738923d010cfb29840bb90d28e2
---

# [AndroidJNI](AndroidJNI.md).CallStaticDoubleMethodUnsafe

## Declaration

```csharp
public static double CallStaticDoubleMethodUnsafe(IntPtr clazz,
IntPtr methodID,
jvalue* args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
