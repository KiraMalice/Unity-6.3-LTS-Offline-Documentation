---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticFloatMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticFloatMethod.html"
source_sha256: 9077f5d2ae19cd6bbf91657d07113a158788fb91619ab527d46c2dd700f19d49
---

# [AndroidJNI](AndroidJNI.md).CallStaticFloatMethod

## Declaration

```csharp
public static float CallStaticFloatMethod(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
