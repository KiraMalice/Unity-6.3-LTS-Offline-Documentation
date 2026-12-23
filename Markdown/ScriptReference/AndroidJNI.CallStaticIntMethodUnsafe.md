---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallStaticIntMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallStaticIntMethodUnsafe.html"
source_sha256: be01544cf51afc2d49a9a37b473c2f6d3c64ef73814bf227746f5bdbb095f403
---

# [AndroidJNI](AndroidJNI.md).CallStaticIntMethodUnsafe

## Declaration

```csharp
public static int CallStaticIntMethodUnsafe(IntPtr clazz,
IntPtr methodID,
jvalue* args);
```

### Description

Invokes the specified `methodID` static method on a Java object, optionally passing in an array of arguments (`args`).

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
