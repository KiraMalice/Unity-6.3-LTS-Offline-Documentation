---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.CallIntMethodUnsafe.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.CallIntMethodUnsafe.html"
source_sha256: 88abb7911454dddc73d807c1c9dcf47cb70793510dad06376bb804f2e915a682
---

# [AndroidJNI](AndroidJNI.md).CallIntMethodUnsafe

## Declaration

```csharp
public static int CallIntMethodUnsafe(IntPtr obj,
IntPtr methodID,
jvalue* args);
```

### Description

Calls a Java instance method defined by `methodID`, optionally passing an array of arguments (`args`) to the method.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
