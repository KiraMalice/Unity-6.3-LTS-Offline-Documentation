---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AndroidJNI.PopLocalFrame.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AndroidJNI.PopLocalFrame.html"
source_sha256: c2aedce274bee8354d9b108949aed5d4a618d01228321861e8e88128fb92554f
---

# [AndroidJNI](AndroidJNI.md).PopLocalFrame

## Declaration

```csharp
public static IntPtr PopLocalFrame(IntPtr ptr);
```

### Description

Pops off the current local reference frame, frees all the local references, and returns a local reference in the previous local reference frame for the given `result` object.

Additional resources: [Java Native Interface Specification (Oracle)](http://download.oracle.com/javase/1.5.0/docs/guide/jni/spec/jniTOC.html)
