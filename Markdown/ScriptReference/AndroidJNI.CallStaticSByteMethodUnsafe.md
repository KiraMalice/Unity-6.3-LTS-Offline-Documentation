---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticSByteMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticSByteMethodUnsafe.html"
source_sha256: 4dcb300d72011852818fe22b39242e9310ff0c7306e80cbc3ea727606f5666fc
---

# [AndroidJNI](AndroidJNI.md).CallStaticSByteMethodUnsafe

## Declaration

```csharp
public static sbyte CallStaticSByteMethodUnsafe(IntPtr clazz,
IntPtr methodID,
jvalue* args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
