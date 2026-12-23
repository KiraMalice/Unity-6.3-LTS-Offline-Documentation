---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticCharMethod.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticCharMethod.html"
source_sha256: 93f9c443752ebb8a59551d4a6cf3844af4be52cb53646c2386cc35604932dae7
---

# [AndroidJNI](AndroidJNI.md).CallStaticCharMethod

## Declaration

```csharp
public static char CallStaticCharMethod(IntPtr clazz,
IntPtr methodID,
jvalue[] args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
