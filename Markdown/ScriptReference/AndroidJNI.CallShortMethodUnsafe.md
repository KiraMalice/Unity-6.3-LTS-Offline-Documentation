---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallShortMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallShortMethodUnsafe.html"
source_sha256: 72f6f0e637f59c50a9d2555291173b81620b165adeb3b1beff93a68ef020921d
---

# [AndroidJNI](AndroidJNI.md).CallShortMethodUnsafe

## Declaration

```csharp
public static short CallShortMethodUnsafe(IntPtr obj,
IntPtr methodID,
jvalue* args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
