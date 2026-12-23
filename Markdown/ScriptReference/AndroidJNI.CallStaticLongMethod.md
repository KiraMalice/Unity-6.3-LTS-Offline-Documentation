---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticLongMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticLongMethod.html"
source_sha256: ea109c046a44ee2a3a2a4d16c3aae77023ff02fd716c0eb300e21bb6dd081a9e
---

# [AndroidJNI](AndroidJNI.md).CallStaticLongMethod

## Declaration

```csharp
public static long CallStaticLongMethod(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
