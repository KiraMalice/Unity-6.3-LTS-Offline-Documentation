---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.EventDispatcherGate.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.EventDispatcherGate.html"
source_sha256: e4238ad02893161ae445a0596aa125d74bcee0590b27c312dc6d329740cc1db7
---

# EventDispatcherGate

struct in
UnityEngine.UIElements

/

Implemented in:[UnityEngine.UIElementsModule](UnityEngine.UIElementsModule.md)

## Declaration

```csharp

```

### Description

Gates control when the dispatcher processes events.

Here is an example of using a gate:
  
  
When the gate is instantiated, it closes automatically, causing the dispatcher to store the events it receives in a queue. At the end of the `using` block, Dispose is called, which triggers opening the gate. When all gates on a dispatcher open, the events stored in the queue are processed. Closing a gate while the event queue is processed does not stop it from being processed. Instead, a new queue is created to store new events.
  
  
Here is an example of using a gate:

```csharp
 public class MyElement : VisualElement
 {
     void Foo()
     {
         using (new EventDispatcherGate(dispatcher))
         {
             // do something that sends events
         }
     }
 }
```

### Constructors

| Constructor | Description |
| --- | --- |
| [EventDispatcherGate](UIElements.EventDispatcherGate-ctor.md) | Constructor. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](UIElements.EventDispatcherGate.Dispose.md) | Implementation of IDisposable.Dispose. Opens the gate. If all gates are open, events in the queue are processed. |
