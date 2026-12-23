---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticShortMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticShortMethodUnsafe.html"
source_sha256: d1bafcf469666e23bef43adc2ecc4de73bc48179f14cc806403efe3966c387cb
---

# [AndroidJNI](AndroidJNI.md).CallStaticShortMethodUnsafe

## Declaration

```csharp
public static short CallStaticShortMethodUnsafe(IntPtr clazz,
IntPtr methodID,
jvalue* args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
