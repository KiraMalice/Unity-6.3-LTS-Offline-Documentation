---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.GetCharArrayElement.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.GetCharArrayElement.html"
source_sha256: 4c8f794594b954081805f7e6b7a2b8db987899ea81cd0ca56481cd2e52c83541
---

# [AndroidJNI](AndroidJNI.md).GetCharArrayElement

## Declaration

```csharp
public static char GetCharArrayElement(IntPtr array,
int index);
```

### Description

Returns the value of one element of a primitive array.

This function is a special case of GetCharArrayRegion(), called with region size set to 1.  
  
Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
