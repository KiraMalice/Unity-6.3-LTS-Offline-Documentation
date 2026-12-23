---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticIntMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticIntMethod.html"
source_sha256: 330d1d8958fd687ed071dd910e5eeb493c93d7a033efce59a8b78eb097f3bfee
---

# [AndroidJNI](AndroidJNI.md).CallStaticIntMethod

## Declaration

```csharp
public static int CallStaticIntMethod(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
