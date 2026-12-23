---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticSByteMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticSByteMethod.html"
source_sha256: 194a7152292b3a3afe15153ce4a165d0e3795de6c996ec5bebecbd75ae6e6516
---

# [AndroidJNI](AndroidJNI.md).CallStaticSByteMethod

## Declaration

```csharp
public static sbyte CallStaticSByteMethod(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
