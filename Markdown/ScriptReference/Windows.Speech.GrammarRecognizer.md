---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Windows.Speech.GrammarRecognizer.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Windows.Speech.GrammarRecognizer.html"
source_sha256: 531e8d2bb446386cb778bdff562f0c63973167f2d83d50828da8554507b7aafe
---

# GrammarRecognizer

class in
UnityEngine.Windows.Speech

/

Inherits from:[Windows.Speech.PhraseRecognizer](Windows.Speech.PhraseRecognizer.md)

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The GrammarRecognizer is a complement to the KeywordRecognizer. In many cases developers will find the KeywordRecognizer fills all their development needs. However, in some cases, more complex grammars will be better expressed in the form of an xml file on disk.
The GrammarRecognizer uses Extensible Markup Language (XML) elements and attributes, as specified in the World Wide Web Consortium (W3C) Speech Recognition Grammar Specification (SRGS) Version 1.0. These XML elements and attributes represent the rule structures that define the words or phrases (commands) recognized by speech recognition engines.

For more information on this format, refer to [www.w3.org/TR/speech-grammar](http://www.w3.org/TR/speech-grammar/) or on MSDN.  
  
There can be many grammar recognizers active at any given point in time, but no two grammar recognizers may use the same grammar file.  
  
Grammar recognizer is currently functional only on Windows 10.

### Properties

| Property | Description |
| --- | --- |
| [GrammarFilePath](Windows.Speech.GrammarRecognizer.GrammarFilePath.md) | Returns the grammar file path which was supplied when the grammar recognizer was created. |

### Constructors

| Constructor | Description |
| --- | --- |
| [GrammarRecognizer](Windows.Speech.GrammarRecognizer-ctor.md) | Creates a grammar recognizer using specified file path and minimum confidence. |

### Inherited Members

### Properties

| Property | Description |
| --- | --- |
| [IsRunning](Windows.Speech.PhraseRecognizer.IsRunning.md) | Tells whether the phrase recognizer is listening for phrases. |

### Public Methods

| Method | Description |
| --- | --- |
| [Dispose](Windows.Speech.PhraseRecognizer.Dispose.md) | Disposes the resources used by phrase recognizer. |
| [Start](Windows.Speech.PhraseRecognizer.Start.md) | Makes the phrase recognizer start listening to phrases. |
| [Stop](Windows.Speech.PhraseRecognizer.Stop.md) | Stops the phrase recognizer from listening to phrases. |

### Events

| Event | Description |
| --- | --- |
| [OnPhraseRecognized](Windows.Speech.PhraseRecognizer.OnPhraseRecognized.md) | Event that gets fired when the phrase recognizer recognizes a phrase. |

### Delegates

| Delegate | Description |
| --- | --- |
| [PhraseRecognizedDelegate](Windows.Speech.PhraseRecognizer.PhraseRecognizedDelegate.md) | Delegate for OnPhraseRecognized event. |
