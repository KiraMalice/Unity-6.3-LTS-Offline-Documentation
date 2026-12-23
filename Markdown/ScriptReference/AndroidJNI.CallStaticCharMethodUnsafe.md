---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticCharMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticCharMethodUnsafe.html"
source_sha256: 67642013c69e726c3cdb946d0958022e9c9d2f5ff0ce369d5f2f24923f7f1f83
---

# [AndroidJNI](AndroidJNI.md).CallStaticCharMethodUnsafe

## Declaration

```csharp
public static char CallStaticCharMethodUnsafe(IntPtr clazz,
IntPtr methodID,
jvalue* args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
