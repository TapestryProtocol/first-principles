# Tapestry from First Principles

**Draft under review.** First written on 10 November 2026 and last changed on 19 December 2026. This is not an official Tapestry document, and any line may still change.

## The problem

Tapestry is built to solve one problem. People, and the programs that act for them, need to agree on what their words mean: what a dog is, and which things are dogs. No one among them is in charge, so no one can settle it for the rest. And the means have to be few, since everyone has to take up the same ones.

This treatise does not show that they will agree. It describes the means they have: what a statement claims, how statements file a thing under a concept, and how each observer comes to a view of their own. Section 9 calls agreement among those views loose consensus, and says that it is a hope and not a result (9.51).

Most of the work is done by one small piece of the graph, the class thread, which section 5 reaches. Here is one.

```
the dog node  →  all dogs  →  all Irish setters  →  Spot
```

Each arrow is an edge, and an edge is something an author has stated. The first states that the set of all dogs is the extension of dog. The second states that the set of all dogs includes the set of all Irish setters. The third states that Spot is an element of the set of all Irish setters. For an observer who accepts all three, Spot is a dog (5.41). Sections 1 to 4 define what those sentences use: a thing, a set, a concept, a statement and the graph.

The lines come in the order of definition, from a thing up to the graph. The reasons run the other way, from the problem down to the axioms. Section 10 says which part of the problem each of Tapestry's own axioms serves.

## How to read this

This treatise rebuilds the core of Tapestry from the ground up: things, sets, concepts, the graph that stands for them, and the observers who judge it. Nothing in it depends on a wire format: there are no event numbers, tags or relays.

Each section opens with a whole-number line, its thesis: one sentence that says what the section establishes. Read alone, the whole-number lines give the whole in nineteen sentences. A thesis carries no label, and no line rests on one.

Every other numbered line carries one of seven labels.

| Label | What it is | What it asks of the reader |
| --- | --- | --- |
| Primitive | A term taken as understood. It is explained, never defined. | To take the term as given |
| Definition | Introduces a term, using terms already introduced and ordinary words. | Nothing: it only fixes usage |
| Axiom | A commitment the system makes without proof. It could have been otherwise. | To grant it, or reject the system |
| Requirement | Something demanded of a tapestry, which a tapestry may fulfil or not. One that fulfils them all is well-formed (8.0). | To test a tapestry against it |
| Theorem | Entailed by the lines cited in brackets after the label. | To check the step |
| Observation | That something is possible, or that one sentence does not entail another. Its ground is the case given beneath it. | To check the case |
| Convention | A choice of name or direction. Nothing rests on it but consistency. | To remember it |

The numbering is hierarchical. Line 3.2 belongs under 3, and 3.21 under 3.2. The label tells how a line stands. The numbers in brackets tell what it stands on.

A definition may use ordinary words, and the lines depend on a few of them. Those few are named here once and are not defined. From arithmetic the treatise takes counting and order. Counting gives "exactly one", "at most one", "twice", "more" and "fewer", and a count that comes to an end. Order gives "first", "next" and "last", and a scale with two ends. From plain logic it takes "every", "some", "no", "and", "or" and "if", and a question with its answer. From language it takes the word and the letter. A word is written as letters in order, and words written with the same letters in the same order are one word.

Three principles of language apply throughout.

1. One term, one meaning. A term introduced in **bold** is used in that sense only.
2. One relation, one verb. The table in the last section gives each verb and the two sorts of thing it joins.
3. A sentence that uses a verb between the wrong sorts of thing is not false. It is meaningless (1.33). "A concept has an element" and "a set subsumes a set" are two such sentences (2.6, 3.3).

The running example is Spot, the Irish setter, the dog and the dog breed. Examples are in italics. An example illustrates a line and is never a premise for one. The case beneath an Observation is the one exception: it is that line's ground.

This is a reconstruction, written from the team's documents named at the end. Where those documents are silent, or use one word in two senses, a choice was made here. Section 10 gives every such choice.

## 1. Things

**1** Everything later is built from four undefined notions: a thing, a relation, a sentence, and one thing standing for another.

The logical terms used throughout are defined here, once.

**1.0** *Primitive.* A **thing** is whatever can be told apart from everything else.

**1.01** *Definition.* A question is **definite** when it has exactly one of two answers, yes or no.

**1.1** *Primitive.* A **relation** is a way one thing can stand to a thing, which may be the same thing or another. When one thing stands that way to a second, the relation holds from the first to the second.

**1.11** *Axiom.* For any relation and any two things taken in order, whether the relation holds from the first to the second is definite. Order matters: whether it holds from a to b is one question, and whether it holds from b to a is another.

**1.12** *Definition.* **Identity** is the relation that holds from each thing to itself and to nothing else.

**1.13** *Theorem (1.11, 1.12).* Identity is definite. For any a and b, either a is the same thing as b or it is not.

**1.2** *Primitive.* A **sentence** is a string of words that puts something forward as so. The sentence **claims** what it puts forward, and what it claims is its **claim**. A sentence is **true** when things are as it claims, and **false** when they are not.

**1.21** *Definition.* One sentence **entails** another when the second cannot be false while the first is true. Several sentences entail another when it cannot be false while all of them are true. A line that "follows from" other lines is entailed by them.

**1.22** *Definition.* A relation **chains** when, for any a, b and c, its holding from a to b and from b to c entails its holding from a to c.

**1.23** *Definition.* A relation **passes through** a second relation when, for any a, b and c, the first holding from a to b and the second holding from b to c entails the first holding from a to c.

**1.24** *Definition.* A **sequence** under a relation is a number of things taken in order, in which the relation holds from each to the next. A **loop** is a sequence whose last thing is also its first.

**1.3** *Axiom.* Whatever this treatise introduces is a thing: a set, a concept, a sentence, a node, a relation, and the rest. Each can therefore stand in relations of its own.

*Example. Spot is a thing. The set of all dogs is a thing. The concept of a dog is a thing. These are three things, not one.*

**1.31** *Definition.* A **sort** is a heading under which this treatise classes things: thing, set, concept, condition, sentence, statement, author, observer, node, concept node, set node, property, property node, schema, schema node, tapestry, requirement, lexicon entry, lexicon, part of speech, relation node, frame, moment, timeline, period, condition node, context, calendar. Sorts overlap. A concept node is also a node, and everything is also a thing. The word "kind" is kept for 3.3.

**1.32** *Definition.* A relation **joins** two sorts of thing when it can hold only from a thing of the first sort to a thing of the second.

**1.33** *Definition.* A sentence is **meaningless** when it uses the verb of a relation between sorts of thing that the relation does not join. A meaningless sentence is neither true nor false.

**1.4** *Primitive.* One thing may **stand for** another, as a name stands for what it names and a portrait for its sitter.

**1.41** *Axiom.* Nothing stands for itself. What stands for a thing is a different thing.

*Example. The name "Spot" has four letters. Spot has four legs.*

**1.42** *Definition.* A **name** is a word, or a string of words, that stands for a thing (1.4). A thing with a name is named.

## 2. Sets

**2** A set is its elements and nothing more, and only a set can have an element or a subset.

**2.0** *Primitive.* A **set** is a collection of things, taken as one thing. The things collected are its **elements**. **Membership** is the relation that holds from a thing to a set when the thing is an element of the set.

**2.1** *Axiom.* A set is its elements and nothing more. Sets with the same elements are the same set.

**2.11** *Theorem (2.1).* No name, order or maker is part of a set. Two descriptions that collect the same things describe one set. A set cannot change: a collection with one element more is a different set.

**2.2** *Theorem (1.11, 2.0).* Membership is definite. For any thing a and any set S, a is an element of S or it is not.

**2.3** *Axiom.* Membership has no loops (1.24).

**2.31** *Theorem (2.3).* No set is an element of itself. There is no set of everything, since it would be one of its own elements.

**2.32** *Axiom.* Short of a loop, sets exist freely. For any things, there is the set of exactly those things. For any set and any definite question about its elements, there is the set of those elements for which the answer is yes.

**2.4** *Definition.* S is a **subset** of T when every element of S is an element of T. The same relation named from T's side: T **includes** S.

**2.41** *Theorem (2.4).* Every set is a subset of itself.

**2.42** *Theorem (2.4, 1.22).* Subset chains. If S is a subset of T and T is a subset of U, then S is a subset of U.

**2.43** *Theorem (2.4, 1.23).* Membership passes through subset. If a is an element of S and S is a subset of T, then a is an element of T.

**2.5** *Observation.* Membership does not chain. "a is an element of S" and "S is an element of T" do not entail that a is an element of T.

*Case. Let S be the set whose only element is Spot, and T the set whose only element is S (2.32). Spot is an element of S, and S is an element of T. The only element of T is S. Spot is not S, since otherwise S would be an element of itself, against 2.31. So Spot is not an element of T.*

**2.6** *Theorem (2.0, 2.4, 1.32, 1.33).* Membership joins a thing to a set. Subset joins a set to a set. Said of anything that is not a set, "it has an element" and "it has a subset" are meaningless.

**2.7** *Definition.* The **empty set** is the set with no elements.

**2.71** *Theorem (2.1, 2.7).* There is only one empty set.

## 3. Concepts

**3** A concept is a rule. Its intension is the set of conditions it asks for, its extension is the set of things that meet them, and the concept is neither of the two sets.

**3.0** *Primitive.* A **concept** is a **rule** of admission: something a thing either **satisfies** or does not. "Concept" and "rule" are two names for one sort of thing. A rule **admits** what satisfies it.

**3.001** *Primitive.* A **judgement** is a decision that something is so. Whoever makes it is an **observer**.

**3.002** *Primitive.* A **procedure** is a series of steps fixed beforehand. Whoever follows the steps on the same thing reaches the same result, and no step asks for a judgement. A result is **computed** when a procedure yields it.

*Example. Long division is a procedure. Two people who divide 91 by 7 both reach 13.*

**3.01** *Axiom.* Whether a thing satisfies a concept is a judgement. For one observer the question is definite, and that is the sense in which 1.11 holds of it: two observers may answer differently. Sections 3 to 8 keep one observer fixed. Section 9 lets the observer vary.

**3.02** *Primitive.* A **condition** is something asked of a thing. A thing **meets** a condition or does not.

*Example. To have four legs is a condition. Spot meets it.*

**3.1** *Definition.* The **intension** of a concept is the set of its conditions (3.02): what a thing must meet to be admitted. To satisfy a concept is to meet every condition in its intension.

**3.11** *Axiom.* A concept is told apart from other concepts by what it takes to satisfy it, and never by which things happen to satisfy it.

**3.12** *Axiom.* A concept is not a set. A rule collects nothing. It admits or it does not.

**3.2** *Definition.* The **extension** of a concept over a set S is the set of those elements of S that satisfy it.

**3.21** *Theorem (3.01, 2.32, 2.1).* Over any one set, a concept has exactly one extension.

**3.22** *Observation.* An extension may be empty.

*Case. Nothing satisfies "unicorn". It is a rule all the same, and its extension is the empty set (2.7).*

**3.23** *Observation.* Two concepts may have the same extension.

*Case. "Animal with a heart" and "animal with kidneys" are different rules. The same animals satisfy both.*

**3.24** *Theorem (3.11, 3.23, 2.1).* A concept is not its extension. If it were, the two concepts of 3.23 would be one concept (2.1), against 3.11. Axiom 3.12 says more: a concept is no set at all.

**3.25** *Definition.* A concept **has as its extension** the set of 3.2. This and having an intension (3.1) are the two relations in this treatise that join a concept to a set.

**3.26** *Theorem (2.6, 3.12).* A concept has no elements and no subsets. Only its two sets can have them: the elements of its intension are conditions, and the elements of its extension are the things that satisfy it.

**3.27** *Definition.* A thing is an **instance** of a concept when it is an element of the concept's extension. By 3.2 this is the relation of satisfying, named from the side of the extension.

**3.3** *Definition.* Concept C **subsumes** concept D when the intension of C is a subset of the intension of D: every condition of C is also a condition of D. D is then **a kind of** C.

*Example. Irish setter keeps every condition of dog and adds more. So dog subsumes Irish setter, and Irish setter is a kind of dog.*

**3.31** *Theorem (3.3, 3.1, 3.2, 2.4).* If C subsumes D, then over any set the extension of D is a subset of the extension of C. Whatever meets every condition of D meets every condition of C. The two subsets point in opposite directions: more conditions, fewer instances.

**3.32** *Observation.* The converse fails. That the extension of D is a subset of the extension of C does not entail that C subsumes D.

*Case. Take the two concepts of 3.23. Over the animals their extensions are one set, so each is a subset of the other (2.41). Neither intension is a subset of the other, so neither concept subsumes the other.*

**3.33** *Theorem (3.3, 2.41, 2.42).* Subsumption chains, and every concept subsumes itself, because subset does.

**3.34** *Theorem (3.26, 3.31, 3.32, 1.33).* "D is a subset of C", said of two concepts, is meaningless. Two different sentences can be meant. One is about intensions: C subsumes D, where it is the intension of C that is the subset. The other is about extensions: the extension of D is a subset of the extension of C. The first entails the second. The second does not entail the first.

**3.5** *Theorem (1.3, 2.0, 3.27).* A concept is a thing, so a concept can be an element of a set, and an instance of another concept.

*Example. Take dog breed as a concept that admits concepts. The concept Irish setter satisfies it, and so is an instance of dog breed.*

**3.51** *Observation.* "x is an instance of C" and "C subsumes x" are different relations, and neither entails the other.

*Case. The concept Irish setter is an instance of dog breed. It is not a kind of dog breed: Spot satisfies Irish setter, and Spot does not satisfy dog breed. The concept Irish setter is a kind of dog. It is not an instance of dog: a concept does not bark.*

**3.52** *Observation.* Instance does not chain. This resembles 2.5, but the middle term here is a concept and not its extension.

*Case. Spot is an instance of Irish setter. Irish setter is an instance of dog breed. Spot is not an instance of dog breed.*

**3.53** *Theorem (3.31, 2.43, 3.27, 1.23).* Instance passes through "is a kind of". If x is an instance of D and D is a kind of C, then x is an instance of C.

*Example. Spot is an instance of Irish setter, and Irish setter is a kind of dog. So Spot is an instance of dog.*

## 4. Statements and the graph

**4** A tapestry is the graph drawn from one record: its nodes are what is kept there under an address, and its edges are what the statements in those nodes claim.

It takes a statement, a record, a node, an edge and a graph to say this exactly, at 4.32.

**4.0** *Primitive.* A **statement** is a sentence that someone has made, by saying it or by writing it down. Whoever made it is its **author**. To **state** something is to make a statement that claims it.

**4.01** *Axiom.* Every statement has exactly one author.

**4.02** *Axiom.* That a statement was made does not entail that it is true. It entails that its author made it, and nothing about what it claims.

**4.03** *Axiom.* Each statement this treatise deals with claims one of two things, either outright or in exactly one context (19.0): that a relation holds from one thing to a thing, or that it does not.

**4.04** *Definition.* An observer **accepts** a statement by judging that it is true.

**4.05** *Definition.* Statements **place** a thing in a set when their claims, taken together, entail that the thing is an element of that set.

**4.06** *Primitive.* A **record** is a lasting store: what is put in one stays there and can be found again. A thing kept in one is **on record**.

**4.1** *Definition.* A **node** is a thing on record that has an **address**: a name (1.42) by which the record finds it.

**4.11** *Axiom.* Every node has exactly one author, who made it. The **content** of a node is what is kept in it: statements by its author.

**4.12** *Convention.* "Tapestry", with a capital, names the team's system and its documents. "A tapestry", without one, is the thing defined at 4.32.

**4.13** *Definition.* A **concept node** is a node that stands for a concept. A **set node** is a node that stands for a set. For short, **the concept of** a concept node is the concept it stands for, and **the set of** a set node is the set it stands for.

**4.14** *Theorem (1.41, 4.13).* A concept node is not a concept, and a set node is not a set.

**4.2** *Definition.* An **edge** is a claim that a named relation (1.42) holds from one node to a node, which may be the same node or another (1.1). The first node is its **source** and the second its **target**. The name of the relation is its **type**. An edge **runs from** its source to its target.

**4.21** *Definition.* An edge is **stated** when some statement claims it. An observer accepts an edge when statements the observer accepts entail it.

**4.22** *Definition.* An edge is **explicit** when the content of some node is a statement of that edge and nothing else. That node is given over to the edge. Otherwise the edge is **implicit**: statements in the content of nodes entail it, and no node is given over to it.

**4.23** *Axiom.* Edges are implicit unless an author chooses otherwise. An author makes an edge explicit when the edge itself is meant to be judged by others. An edge of any type may be made explicit, but not every edge of a tapestry can be (8.34). Tapestry's documents name four types that are usually explicit. This treatise treats three: an enumeration (7.3), an import (9.41) and a supersession (9.43). The fourth says that one node was made from another.

**4.3** *Definition.* A **graph** is a set of nodes together with a set of edges that run from nodes of that set to nodes of that set.

**4.31** *Definition.* A **path** is a sequence of edges in which the target of each is the source of the next. A path runs from the source of its first edge to the target of its last. An edge **lies on** a path when it is in the sequence. A node lies on a path when it is the source or the target of such an edge.

**4.32** *Definition.* A **tapestry** is the graph (4.3) drawn from one record (4.06). Its nodes are all the nodes on that record (4.1). Its edges are all the edges that the statements made outright (19.1) in the content of those nodes claim or entail (4.2, 4.22). The statements **of** a tapestry are the statements in the content of its nodes (4.11).

**4.33** *Axiom.* A record keeps only as many nodes as can be counted to an end. A tapestry is therefore **finite**: its nodes and its edges can each be counted to an end.

**4.4** *Axiom.* A tapestry is closed on its nodes. The sets that its set nodes stand for are sets of its nodes, and the concepts that its concept nodes stand for may admit things off the record too. The set over which extensions are taken (3.2) is the set of its nodes.

**4.41** *Convention.* A node may also stand for something outside the record, as the node Spot stands for a dog. That relation lies outside this treatise. From here on, "Spot" names the node.

**4.5** *Axiom.* Membership is stated, not computed. In a tapestry a node is an instance of a concept exactly when statements that the observer accepts place it in the concept's extension. No procedure works it out from the node's content. This is how the judgement of 3.01 is made.

**4.52** *Theorem (2.11, 4.13, 4.5).* Which set a set node stands for depends on which statements are accepted. Under another observer, or once further statements are made, the same node stands for a different set. A set cannot change (2.11). This is why node and set are kept apart. Like satisfying (3.01), what a set node stands for is definite for one observer and may differ between two.

**4.6** *Definition.* A node may keep in its content edges that statements in other nodes already entail. A set node may keep its elements in this way, and a property node (7.01) its allowed values. What is kept in this way is a **copy** of those edges.

**4.61** *Axiom.* A copy decides nothing. Where a copy and the edges it copies disagree, the edges are right and the copy is remade.

## 5. Class threads

**5** A class thread gives three relations of sections 2 and 3 as edges, one after another: a concept has its extension, a set includes a set, a set has an element.

**5.0** *Definition.* A **class-thread edge** is an edge of one of three types: initiation, propagation or termination.

**5.1** *Definition.* An **initiation** edge runs from a concept node to a set node. It claims: the set of the target is the extension of the concept of the source. Tapestry's name for the type is `IS_THE_CONCEPT_FOR`.

**5.11** *Requirement.* Every concept node is the source of exactly one initiation edge. This is the counterpart of 3.21: one concept, one extension.

**5.12** *Definition.* Where a concept node is the source of exactly one initiation edge, the target of that edge is the **superset** of the concept node.

**5.13** *Convention.* "Superset" is used only as that noun: one set node for each concept node. For the relation between two sets this treatise uses "includes" (2.4).

**5.14** *Theorem (5.12, 4.13).* Every superset is a set node. A set node need not be a superset.

**5.15** *Convention.* In the examples from here on, "dog" names a concept, "the dog node" its concept node, "all dogs" the superset of that node, and "the set of all dogs" the set that superset stands for.

**5.2** *Definition.* A **propagation** edge runs from a set node to a set node. It claims: the set of the source includes the set of the target. Tapestry's name for the type is `IS_A_SUPERSET_OF`, to be read as "includes".

**5.21** *Theorem (5.2, 2.42).* The relation that propagation edges claim is one that chains.

**5.3** *Definition.* A **termination** edge runs from a set node to any node. It claims: the target is an element of the set of the source. Tapestry's name for the type is `HAS_ELEMENT`.

**5.31** *Observation.* The relation that termination edges claim does not chain.

*Case. Let the set of T have one element, the set node S, and the set of S one element, the node x. A termination edge runs from T to S and another from S to x. As in 2.5, x is not an element of the set of T.*

**5.32** *Convention.* The direction of a class-thread edge is fixed by its type. An initiation edge runs from the concept node. A propagation edge runs from the node of the including set. A termination edge runs from the node of the set to the element. Direction has nothing to do with authorship: which author states an edge is settled by each wire format, not here.

**5.4** *Definition.* A **class thread** is a path made of one initiation edge, then any number of propagation edges, possibly none, then one termination edge.

*Example. A class thread runs from the dog node to all dogs, then to all Irish setters, then to Spot. Its edges are an initiation, a propagation and a termination.*

**5.41** *Theorem (5.1, 5.2, 5.3, 2.43, 3.27, 4.21).* If a class thread whose every edge the observer accepts runs from concept node N to node x, then x is an instance of the concept of N. The termination edge claims that x is an element of a set. Each propagation edge claims that the set before includes that set, so x is an element of every set back along the path (2.43). The initiation edge claims that the first of those sets is the extension.

**5.42** *Theorem (5.1, 5.2, 5.3, 2.42, 2.5).* Among paths made only of class-thread edges, those of the form in 5.4 are the only ones whose claims entail that the last node is an instance of the concept of the first. Only an initiation edge claims anything of a concept, so the path must begin with one. Propagation edges may follow in any number, since inclusion chains. The first termination edge reaches an element, and membership does not chain, so no later edge adds a claim about that extension.

**5.43** *Axiom.* In a tapestry, statements place a node in an extension only by way of a class thread. With 5.41 and 4.5: x is an instance of the concept of N exactly when a class thread whose every edge the observer accepts runs from N to x.

**5.44** *Requirement.* Wherever the statements of a tapestry place a node in the extension of the concept of a concept node N (4.05), a class thread runs from N to the node.

**5.5** *Definition.* The **concept graph** of a concept node is the graph made of every node and every edge that lies on some class thread running from it.

**5.6** *Theorem (3.31, 5.2).* Let N stand for C and M for D. If C subsumes D, the extension of D is a subset of the extension of C. A propagation edge from the superset of N to the superset of M claims exactly that.

**5.61** *Theorem (3.32, 5.6).* That edge claims less than subsumption. It claims that every instance of D is an instance of C, which is what subsumption guarantees (3.31). It does not claim that C subsumes D.

## 6. Vertical integration

**6** Vertical integration ties concept nodes together with class-thread edges, and only one of its two forms makes the instances of one concept instances of the other.

**6.0** *Definition.* A node **belongs to** a concept node when it lies in that node's concept graph (5.5), or is one of its property nodes or its schema node (7.01, 7.21). Two concept nodes are **integrated** when an edge runs from a node that belongs to one to a node that belongs to the other.

**6.1** *Definition.* **Vertical integration** is integration by a propagation edge or a termination edge.

**6.11** *Definition.* Integration **by subset** is by a propagation edge from a set node that belongs to one concept node to a set node that belongs to the other.

*Example. A propagation edge runs from all dogs to all Irish setters.*

**6.12** *Definition.* Integration **by element** is by a termination edge from a set node that belongs to one concept node to a node that belongs to the other. The plainest case is a target that is itself a concept node.

*Example. A termination edge runs from all dog breeds to the Irish setter node.*

**6.2** *Theorem (5.4, 5.41, 5.43).* Let N stand for C and M for D. If a path of propagation edges that the observer accepts runs from the superset of N to the superset of M, every instance of D is an instance of C. Any accepted class thread from M to a node can be reached from N instead, by way of that path.

**6.21** *Theorem (5.43).* The instances of the concept of N are exactly the targets of accepted termination edges whose source is the superset of N, or a set node to which a path of accepted propagation edges runs from that superset.

**6.22** *Theorem (5.42).* Integration by element has no such consequence. If x is an instance of D, and the node M that stands for D is an instance of a third concept E, nothing entails that x is an instance of E.

*Example. Spot is an instance of Irish setter, and the Irish setter node is an instance of dog breed. Spot is not thereby an instance of dog breed.*

**6.23** *Observation.* A propagation edge from the superset of N to the superset of M may be true where C does not subsume D. Where C subsumes D, what the edge claims holds over any set (3.31). Where C does not, it holds only by which things are instances of D, and statements that place one more node in the extension of D may conflict with the edge (9.03).

*Case. Let pet of Alice be a concept, and let every pet of Alice be a dog. A propagation edge runs from all dogs to all pets of Alice, and what it claims is true (5.2). Dog does not subsume pet of Alice, since to be a dog is no condition of being a pet of Alice. Now let a termination edge run from all pets of Alice to Tom, and let another statement claim that Tom is not an element of the set of all dogs (4.03). The three statements conflict (2.43, 9.03), and no view has all three (9.12). With Irish setter instead of pet of Alice, true statements cannot bring this about: every Irish setter is a dog over any set (3.31).*

**6.3** *Theorem (2.32, 5.3).* A node may be an element of several sets, and so an instance of several concepts. Nothing limits a thing to one set.

*Example. Spot is an instance of animal, of dog and of Irish setter.*

**6.4** *Convention.* "Vertical" names the direction of a class thread, drawn with the concept node at the top and the element at the bottom. "Up" is toward the concept node.

## 7. Properties and horizontal integration

**7** Horizontal integration makes the instances of one concept the allowed values of a property of another.

**7.0** *Definition.* A **property** of a concept is a named relation that holds from each instance of the concept to at most one thing. That thing is the instance's **value** for the property.

*Example. Breed is a property of dog. Spot's value for breed is the Irish setter node.*

**7.01** *Definition.* A **property node** is a node that stands for a property. A **property-of** edge runs from a property node to a concept node. It claims: the property is a property of the concept of the target. The source is then one of the target's property nodes. Tapestry's name for the type is `IS_A_PROPERTY_OF`. In Tapestry the edge does not reach the concept node in one step: it runs from a property node to the concept's primary property node, or, when the property is nested inside another, to that property's node.

**7.02** *Theorem (1.41, 7.01).* A property node is not a property.

**7.1** *Definition.* The **range** of a relation is a set to which everything the relation holds to must belong. A property's values are what it holds to (7.0), and an element of a property's range is an **allowed value**.

**7.2** *Definition.* A condition is **checkable** when whether a node meets it is computed from the node's content (3.002). The answer is then the same for every observer.

**7.21** *Definition.* The **schema** of a concept is a set of checkable conditions on properties that is kept with the concept: for each property, that a value lies in the range, and for some properties, that a value is present. A value is present in a node when a statement in its content claims that the property holds from the node to some thing (7.0). Each condition of the schema is one of the concept's conditions (3.1). The schema need not hold every condition of the concept, nor every checkable one. Meeting the schema makes no node an instance: that is settled as 4.5 says. A **schema node** is a node that stands for a schema. A **schema-of** edge runs from a schema node to a concept node. It claims: the schema is the schema of the concept of the target, so each of its conditions is one of that concept's conditions. Tapestry's name for the type is `IS_THE_JSON_SCHEMA_FOR`.

**7.22** *Definition.* A node is **valid** for a concept when its content meets every condition of the concept's schema.

**7.23** *Theorem (3.1, 3.27, 7.21, 7.22).* Every instance of a concept is valid for it. An instance satisfies the concept (3.27), so it meets every condition in the intension (3.1), and the conditions of the schema are among those (7.21).

**7.24** *Observation.* The converse fails. That a node is valid for a concept does not entail that it is an instance of it.

*Case. Let the schema of dog have one condition: that a value for breed is present. An author makes a node whose content gives a value for breed, and no statement that the observer accepts places that node in the extension of dog. The node is valid for dog. By 4.5 it is not an instance of dog.*

**7.25** *Theorem (3.27, 4.05, 7.21, 7.23).* Let a schema-of edge run from a schema node to a concept node N, and let the content of a node x not meet some condition of the schema that the source stands for. Then the schema-of edge and any statements that place x in the extension of the concept of N are not all true. If they were, x would be an instance of the concept (4.05, 3.27) and the schema would be the concept's (7.21), so x would be valid (7.23), and its content shows that it is not. Which of them is false is not computed. Either x is placed where it does not belong, or the schema has a condition that is none of the concept's. To say which is a judgement (3.01). No observer accepts them all (9.35).

*Example. A termination edge runs from all dog breeds to Spot. The schema kept with dog breed has one condition: that a value for country of origin is present. Spot's content has no such value. Either the termination edge is false and Spot is no dog breed, or the schema-of edge is false and being a dog breed does not take a country of origin.*

**7.3** *Definition.* An **enumeration** edge runs from a set node to a property node. It claims: the set of the source is the range of the property the target stands for. Tapestry's name for the type is `ENUMERATES`.

**7.31** *Definition.* **Horizontal integration** is integration by an enumeration edge: its source is a set node that belongs to one concept node, and its target is a property node of the other.

*Example. An enumeration edge runs from all dog breeds to the breed node, which is a property node of the dog node. Spot's value for breed must be an instance of dog breed. The Irish setter node is one.*

**7.32** *Theorem (7.3, 7.1, 5.1, 3.27, 4.4).* Where the observer accepts an enumeration edge from the superset of N to a property node, every allowed value of that property is an instance of the concept of N. A value is therefore a node, and may be a concept node with a concept graph of its own.

**7.33** *Theorem (4.6, 4.61).* The allowed values kept in the content of a property node or a schema node are a copy. They are remade whenever the enumerating set node comes to stand for a different set.

**7.34** *Theorem (5.0, 6.1, 7.31).* Vertical and horizontal integration differ by the type of edge and not by the source: one set node may be the source of both. A vertical edge claims that a set includes a set, or has an element. A horizontal edge claims that a set is the range of a property.

**7.4** *Convention.* "Horizontal" means across, from the concept graph of one concept node to a property node of another, neither up nor down a class thread.

*Example. The Irish setter node comes up twice in what is stated about Spot. Vertically, a termination edge runs from all Irish setters to Spot. Horizontally, Spot's value for breed is the Irish setter node, which is an instance of dog breed.*

![The running example: 8 nodes, 8 edges](figures/running-example.svg)

*The running example · 8 nodes, 8 edges*

Read down for vertical integration and across for horizontal. The Irish setter node is reached twice. A propagation edge runs from all dogs to its superset, which claims that every Irish setter is a dog. Only a kind-of edge (16.0) would claim that Irish setter is a kind of dog (5.61). A termination edge runs from all dog breeds to the node itself, which makes it an instance of dog breed. The dashed line is the property-of edge of 7.01.

## 8. Well-formedness

**8** A tapestry is well-formed when it fulfils nine requirements. One of them, that there be no orphans, entails a loop, and another entails one as short as a loop can be.

**8.0** *Definition.* A **requirement** is what a line with that label demands of a tapestry. A tapestry **fulfils** a requirement when what the requirement demands is true of it. A tapestry is **well-formed** when it fulfils requirements 5.11, 5.44, 8.1, 8.21, 8.24, 8.25, 8.4, 8.5 and 8.51.

**8.01** *Axiom.* A tapestry need not be well-formed. A concept node may lack its superset, and a node may be an instance of no concept. Failures of a requirement are to be found and reported. No statement is kept out because of them.

**8.1** *Requirement.* No two nodes have the same address, and no node has two addresses. Two nodes may still stand for one thing (9.4).

**8.2** *Definition.* An **orphan** is a node that is an instance of no concept.

**8.21** *Requirement.* There are no orphans.

**8.22** *Theorem (8.21, 4.13, 4.22, 7.01, 7.21).* In a well-formed tapestry, every concept node, set node, property node and schema node, and every node given over to an explicit edge, is an instance of some concept.

**8.23** *Definition.* A **meta-concept** is a concept whose instances are nodes that a tapestry's own structure is made of. Tapestry's documents name nine. Five admit exactly the nodes of one sort of this treatise: "class thread header" admits the concept nodes, "superset" the supersets (5.12), "set" the set nodes, "property" the property nodes and "JSON schema" the schema nodes. A sixth, "relationship", admits the nodes given over to explicit edges (4.22). A seventh, "relationship type", admits the relation nodes (13.0). The other two, "node type" and "list", admit nodes that this treatise does not treat.

**8.24** *Requirement.* Every superset is an instance of the meta-concept named "superset".

**8.25** *Requirement.* Every concept node is an instance of the meta-concept named "class thread header".

**8.3** *Theorem (8.21, 5.43, 4.33, 1.24).* In a well-formed tapestry there is a loop of concept nodes. Take any concept node. By 8.21 it is an instance of some concept, and by 5.43 that concept has a concept node. That node is in turn an instance of some concept, and so on. This is a sequence of concept nodes, each an instance of the concept of the next. The tapestry is finite, so some node comes up twice. From its first appearance to its second, the sequence is a loop.

**8.31** *Theorem (8.25, 5.43).* In a well-formed tapestry there is a loop of a single concept node. By 8.25 every concept node is an instance of the meta-concept named "class thread header", and by 5.43 that meta-concept has a concept node. So that node is an instance of the concept it stands for. It need not be the only one: wherever every concept node is an instance of some other concept as well, the concept node of that concept is an instance of its own concept too.

**8.32** *Theorem (2.31, 4.14).* The loop of 8.31 is not a loop under membership, which 2.3 excludes. The concept node is an element of a set of nodes. It is not that set, and it is not the concept.

**8.33** *Theorem (8.24, 5.14, 8.23).* A well-formed tapestry has a further loop. The superset of the meta-concept named "superset" is itself a superset. By 8.24 it is an instance of that meta-concept, and so an element of the set it stands for. Where a tapestry also states that the set of all set nodes includes the set of all supersets, as Tapestry's glossary does, the same follows for the superset of the meta-concept named "set". Again no set is an element of itself: the element is a node.

**8.34** *Theorem (8.21, 5.43, 4.22, 4.33).* If every edge of a well-formed tapestry were explicit, there would be a loop of termination edges, each placing the node given over to the next. An explicit edge has a node given over to it. By 8.21 that node is an instance of some concept, which by 5.43 takes a termination edge to it. That edge would be explicit too, and would need another, and the tapestry is finite. The loop is avoided wherever one of these termination edges is left implicit, which is the default (4.23).

**8.4** *Requirement.* Take any concept node N, any node that statements of the tapestry place in the extension of the concept of N, and any schema node from which a schema-of edge runs to N. The content of the node meets every condition of the schema that the schema node stands for. This is demanded of all that is stated, whether or not an observer accepts it. Among the statements that one observer accepts it cannot fail (9.35).

**8.5** *Requirement.* At most one schema-of edge runs to any concept node.

**8.51** *Requirement.* Every concept node has a **short name**, by which its values are marked in the content of a node. No two concept nodes of one author have the same short name. The need comes from 6.3: one node may be an instance of several concepts, and its content must keep each concept's values apart.

## 9. Authors, observers and trust

**9** The observer kept fixed since 3.01 is one of many, so every extension in a tapestry is an extension for someone.

**9.0** *Axiom.* Any author may state anything about anything. Nothing prevents a statement being made, and no one can prevent statements being made about them.

**9.01** *Definition.* Two statements **contradict** each other when one claims that a relation holds from a to b and the other claims that it does not (4.03).

**9.02** *Theorem (9.0, 4.02).* Statements that contradict each other may both be on record. Neither removes the other.

**9.03** *Definition.* Statements **conflict** when they cannot all be true: their claims, taken together with what is computed from the content of nodes (3.002), entail that a relation both holds and does not hold from one thing to another. Two statements that contradict each other conflict. Three or more may conflict where no two of them contradict each other.

*Example. One statement claims that the set of all dogs includes the set of all Irish setters. A second claims that Spot is an element of the set of all Irish setters. A third claims that Spot is not an element of the set of all dogs. No two of these contradict each other. The first two entail what the third denies (2.43).*

**9.11** *Definition.* The **view** of an observer is the set of statements of the tapestry that the observer accepts (4.04).

**9.12** *Axiom.* No statements in a view conflict (9.03). In particular, no two of them contradict each other (9.01).

**9.13** *Axiom.* Nothing is decided when a statement is made. Whether it is accepted is decided by each observer, for that observer's view alone.

**9.2** *Definition.* For each observer and each author there is a **degree of trust**: one position on a scale from none to full.

**9.21** *Axiom.* Degrees of trust are computed (3.002). A stated procedure, the **method**, yields them from the statements that authors make about one another. No one assigns them.

**9.22** *Axiom.* Whether an observer accepts a statement depends only on the statements of the tapestry and on that observer's degrees of trust in their authors. How it depends is for the method to say.

**9.23** *Theorem (9.21, 9.22).* Trust and acceptance depend on each other. Trust is computed from statements, and which statements count depends on trust. A method must therefore yield both together: a view and a set of degrees of trust that agree with each other. How it does so lies outside this treatise.

**9.24** *Theorem (9.21, 4.0, 4.02).* A degree of trust, once stated, is a statement like any other. It has an author, and its being stated does not entail that it is true.

**9.3** *Theorem (4.5, 9.11, 9.12).* In one view each set node stands for exactly one set. Its elements are the nodes that the statements of that view place there.

**9.31** *Theorem (9.3, 5.1, 4.52).* The extension of a concept, in a tapestry, is relative to a view. Two observers may have different extensions for one concept node. Nothing in the tapestry decides between them.

**9.32** *Axiom.* No view is privileged. No extension, no degree of trust and no count is true apart from some observer's view.

**9.33** *Theorem (2.2, 9.3, 9.12).* Within one view, membership is definite, as 2.2 requires. Two views may answer differently. Disagreement is possible between views and never within one.

**9.34** *Theorem (4.11).* Two things do not vary from view to view. One is the definitions of this treatise, which fix what "element", "subset", "instance" and "class thread" mean for every observer. The other is the content of each node, which is its author's and is the same for all.

**9.35** *Theorem (4.21, 5.41, 7.25, 9.03, 9.12).* No observer accepts both a schema-of edge to a concept node N and a class thread from N to a node whose content does not meet every condition of the schema that the edge's source stands for. The statements that entail the two conflict (7.25, 9.03), and a view has no statements that conflict (9.12). All of them may still be on record (9.0). That is a failure of 8.4, to be found and reported (8.01). An observer accepts the class thread, or the schema-of edge, or neither.

**9.4** *Axiom.* Concept nodes by different authors may stand for one concept. Whether two concept nodes do is a judgement, made by each observer.

**9.41** *Definition.* An **import** edge runs from one author's concept node to another author's. It claims: the two nodes stand for one concept. Its author is the author of its source. Tapestry's name for the type is `IMPORT`.

**9.42** *Theorem (9.41, 5.1, 3.21, 2.41).* If an import is true, the supersets of the two nodes stand for one set, so each of the two sets includes the other. Tapestry's documents draw only one of the two inclusions: a propagation edge from the superset of the source to the superset of the target.

**9.43** *Definition.* A **supersession** edge runs from one author's concept node to another author's. It claims: the source is to be adopted instead of the target (9.5). Nothing is removed by it. The target stays on record, and the edge is itself stated, for other observers to accept or not. Tapestry's name for the type is `SUPERCEDES`.

**9.5** *Definition.* Among the concept nodes that an observer judges to stand for one concept, the observer **adopts** one: the node from whose superset the observer takes the extension, and from whose schema node the schema.

**9.51** *Definition.* **Loose consensus** on a concept is the case where observers, each with a separate view, adopt the same concept node. It is closer the more elements their extensions for that node share. That it comes about is a hope and not a result: nothing in this treatise entails it.

## 11. Lexicons

**11** A lexicon is a set of nodes that stand for words, and a part of speech is a concept that admits some of those nodes by the positions their words can take in sentences.

This section adds terms and changes none of the counts in section 10.

**11.0** *Definition.* A **lexicon entry** is a node (4.1) that stands for (1.4) a word, or for a name of more than one word (1.42).

*Example. The dog entry stands for the word "dog", and the Irish setter entry for the name "Irish setter". The dog entry is not the dog node, which stands for a concept (4.13).*

**11.01** *Definition.* A lexicon entry **is an entry for** a node when what the entry stands for is a name (1.42) of what the node stands for. For a concept node, that is a name of its concept (4.13).

*Example. The Spot entry is an entry for the Spot node, and the dog entry for the dog node.*

**11.02** *Observation.* One entry may be an entry for two concept nodes, and one concept node may have two entries.

*Case. "Work" is a name of two concepts, the one in "the work is done" and the one in "they work late". Given a concept node for each, the work entry is an entry for both. "Irish setter" and "red setter" are names of one concept, so the Irish setter entry and the red setter entry are both entries for the Irish setter node.*

**11.1** *Definition.* A **lexicon** is a set (2.0) of lexicon entries.

**11.11** *Theorem (2.11, 4.52, 11.1).* A lexicon has no order, and a lexicon with one entry more is a different lexicon. A set node that stands for a lexicon can come to stand for a larger one once further statements are made.

**11.2** *Definition.* A lexicon **suffices for** a sentence (1.2) when the sentence can be split into words and names, each of which an entry of the lexicon stands for.

*Example. A lexicon with entries for "Spot", "is", "an" and "Irish setter" suffices for "Spot is an Irish setter". It suffices as well for "an Irish setter is Spot". The sentence puts its words in order, and a lexicon has no order (11.11).*

**11.21** *Observation.* A lexicon may suffice for a sentence that is meaningless, and for one that is false.

*Case. A lexicon with entries for "a", "concept", "has", "an" and "element" suffices for "a concept has an element", which is meaningless (2.6, 1.33). One with entries for "Spot", "is", "a" and "cat" suffices for "Spot is a cat", which is false.*

**11.3** *Definition.* A **part of speech** is a concept (3.0) one of whose conditions (3.02) is to be a lexicon entry. Its other conditions are about the positions in sentences that the entry's word or name can take.

*Example. Noun, verb, adjective and adverb are parts of speech. One condition of verb is that the entry's word can take the position of "eat" in "dogs eat". Like dog breed (3.5), part of speech can itself be taken as a concept, and noun and verb are among its instances.*

**11.31** *Theorem (3.1, 3.27, 11.3).* Every instance of a part of speech is a lexicon entry.

**11.32** *Theorem (3.3, 3.31, 11.3).* If the only condition of a concept is to be a lexicon entry, that concept subsumes every part of speech. Each part of speech is then a kind of it, and over any set its extension includes the extension of each part of speech.

*Example. Let the lexicon entry node stand for that concept. A propagation edge from the superset of the lexicon entry node to the superset of the verb node claims that inclusion for verb. It claims less than the subsumption (5.6, 5.61).*

**11.33** *Observation.* One lexicon entry may be an instance of two parts of speech.

*Case. "Work" is in a noun's position in "the work is done" and a verb's in "they work late". Both are written with the same letters in the same order, so they are one word, and the work entry stands for it. That entry is an instance of noun and of verb.*

## 12. Know-how

**12** Know-how is what things call for: calling for is a primitive, since nothing said of what is entails what should be done, and barring, suggesting, and what a concept's instances call for, strictly or unless excepted, are defined from it.

This section adds one primitive and two axioms to the counts in section 10.

**12.0** *Primitive.* A thing **calls for** a concept when an act that satisfies the concept should be done about the thing.

*Example. A pan of burning oil calls for covering it with a lid. The concept admits acts: each covering of that pan with a lid satisfies it.*

**12.01** *Axiom.* Whether a thing calls for a concept is a judgement (3.001). For one observer the question is definite, as in 3.01, and two observers may answer differently.

**12.02** *Observation.* Statements about what a thing is do not entail what it calls for.

*Case. Two cooks accept the same statements about a pan: it holds oil, the oil is burning, a lid lies beside it. One judges that the pan calls for the lid, and the other that it calls for water. Each judgement is definite for the one who makes it (12.01). The statements they both accept are the same, so those statements entail neither judgement.*

**12.03** *Axiom.* What a thing calls for can be done together. For all the concepts a thing calls for, there are acts, one satisfying each, that can all be done.

**12.1** *Definition.* A thing **bars** a concept when it calls for refraining from every act that satisfies the concept.

*Example. A pan of burning oil bars pouring water on it.*

**12.11** *Theorem (12.03, 12.1, 9.03).* A thing that bars a concept does not call for it. An act that satisfies the concept cannot be done together with refraining from every such act, so by 12.03 the thing does not call for both. A statement that a thing calls for a concept and a statement that it bars the concept therefore conflict (9.03).

**12.2** *Definition.* A thing **suggests** a concept when it calls for considering the concept.

*Example. Smoke under a door suggests fire. It calls for considering whether there is a fire, and for nothing more.*

**12.21** *Theorem (4.05, 4.5, 12.2).* Suggesting places nothing. That a thing suggests a concept claims that something should be considered, and entails of no thing that it is an instance of the concept. Only statements whose claims entail membership place a node (4.05), and in a tapestry only placing makes a node an instance (4.5).

**12.3** *Definition.* A concept C **prescribes** a concept D when every instance of C calls for D. C **forbids** D when every instance of C bars D, and C **points to** D when every instance of C suggests D.

*Example. Burning oil forbids pouring water on it.*

**12.31** *Theorem (12.3, 6.2).* Whatever a concept prescribes, forbids or points to, so does every concept whose instances are all instances of it. In a tapestry that is so wherever a path of accepted propagation edges runs from the superset of the first concept's node to the superset of the second's (6.2).

**12.32** *Theorem (12.11, 12.3).* No concept that has an instance both prescribes and forbids one concept. Its instance would call for the concept and bar it, which no thing does (12.11).

**12.4** *Definition.* In a view, a concept E is **narrower** than a concept C when the statements of the view entail that every instance of E is an instance of C, and do not entail that every instance of C is an instance of E.

**12.41** *Definition.* In a view, a concept C prescribes D **unless excepted** when every instance of C calls for D, except the instances of narrower concepts that, in that view, forbid D, strictly or unless excepted, or are stated not to prescribe D (4.03), and except the things that, in that view, bar D or are stated not to call for D. Forbidding and pointing to, unless excepted, are defined in the same way. Forbidding D gives way to a narrower concept that prescribes D or is stated not to forbid it, and to a thing that calls for D or is stated not to bar it. Pointing to D gives way to a narrower concept stated not to point to it, and to a thing stated not to suggest it.

*Example. Fire prescribes water unless excepted. Burning oil is narrower than fire and forbids water. A pan of burning oil bars water, and a wastebasket of burning paper calls for it.*

**12.42** *Theorem (12.4, 12.41, 9.03).* A concept that prescribes D unless excepted does not conflict with a narrower concept that forbids D. The first claims nothing of the narrower concept's instances, and the second claims nothing of any other thing.

**12.43** *Observation.* Two concepts, neither narrower than the other, may prescribe and forbid one concept unless excepted, and meet at a thing that is an instance of both. The statements that place the thing then conflict with the two.

*Case. An electrical fire forbids water unless excepted, and a fire in a wastebasket prescribes it unless excepted. A lamp falls into a wastebasket and sets it alight. That fire is an instance of both concepts, and neither concept is narrower than the other, so neither statement excepts the other's instances. The fire would call for water and bar it, which no thing does (12.11). A statement about a concept narrower than both, such as an electrical fire in a wastebasket, settles which holds there.*

**12.5** *Definition.* A **prescription** edge runs from a concept node to a concept node. It claims: the concept of the source prescribes the concept of the target. A **prohibition** edge claims that it forbids it, and a **suggestion** edge that it points to it. Each of the three types has a second form, which claims the same unless excepted. Tapestry has no names for these types yet.

**12.51** *Theorem (5.0, 5.43, 12.5).* No edge of the types in 12.5 places a node. Statements place a node in an extension only by way of a class thread (5.43), and none of these edges is a class-thread edge (5.0).

## 13. Relations

**13** A relation can have a node, whose name is the type of the edges that claim it, and an inverse, a domain, a range and a lift from a concept; things related three or more at a time fill the slots of a frame.

This section adds terms and changes none of the counts in section 10.

**13.0** *Definition.* A **relation node** is a node that stands for a relation (1.1). Its name is the type of the edges that claim the relation (4.2). For short, **the relation of** a relation node is the relation it stands for.

*Example. The trained-under node stands for the relation that holds from a person to whoever trained them. An edge of type "trained under" from the Alice node to the Bob node claims that Alice trained under Bob.*

**13.01** *Theorem (1.41, 13.0).* A relation node is not a relation.

**13.02** *Theorem (7.0, 7.01, 13.0).* Every property node is a relation node. A property is a relation (7.0), and a property node stands for it (7.01).

**13.1** *Definition.* The **inverse** of a relation is the relation that holds from b to a exactly when the first holds from a to b.

*Example. "Includes" is the inverse of "is a subset of" (2.4). "Trained" is the inverse of "trained under".*

**13.11** *Theorem (1.21, 13.1).* A statement that a relation holds from a to b entails that its inverse holds from b to a. The inverse of the inverse of a relation is the relation itself.

**13.12** *Definition.* An **inverse-of** edge runs from a relation node to a relation node. It claims: the relation of the target is the inverse of the relation of the source. Tapestry has no name for the type yet.

**13.2** *Definition.* In a statement that a relation holds, or does not hold, from a to b (4.03), a is the statement's **subject** and b its **object**.

*Example. In "Spot chases the cat next door", Spot is the subject and the cat the object. "The cat next door is chased by Spot" states the inverse, and its subject is the cat.*

**13.21** *Theorem (13.11, 13.2).* A statement of a relation from a to b and a statement of its inverse from b to a entail each other, and the subject of each is the object of the other.

**13.3** *Definition.* The **domain** of a relation is a set to which everything the relation holds from must belong. Its range is the set of 7.1: a set to which everything it holds to must belong.

**13.31** *Definition.* A **domain-of** edge runs from a set node to a relation node. It claims: the set of the source is the domain of the relation of the target. A **range-of** edge runs from a set node to a relation node that is not a property node, and claims in the same way that the set of the source is the relation's range. A property's range is claimed by an enumeration edge (7.3). Tapestry has no names for these types yet.

**13.32** *Theorem (4.2, 9.03, 13.3, 13.31).* An edge of a relation's type whose source node is not an element of the set of a domain-of edge to that relation's node conflicts with the domain-of edge. The same holds of an edge whose target is not an element of the set of a range-of edge.

*Example. Let the set of all people be the domain and the range of "trained under". An edge of that type from the Alice node to a rock's node conflicts with the range-of edge.*

**13.4** *Definition.* The **lift** of a relation holds from a concept C to a thing b when the relation holds from every instance of C to b.

*Example. The lift of "fears" holds from the concept cat to Spot when every cat fears Spot.*

**13.41** *Definition.* The lift of a relation holds from C to b unless excepted, in a view, in the way of 12.41: it holds from every instance of C to b, except the instances of narrower concepts (12.4) from which, in that view, the lift is stated not to hold to b, and except the things from which, in that view, the relation is stated not to hold to b (4.03).

*Example. The lift of "fears" holds from cat to Spot unless excepted. Cats raised with dogs are narrower than cats, and the view states that the lift does not hold from them to Spot. Tom, a cat raised with dogs, need not fear Spot, and neither need Felix, of whom the view states that he does not fear Spot.*

**13.42** *Theorem (4.03, 4.05, 9.03, 13.4).* Where the lift of a relation holds from C to b, with no exception, a statement that the relation does not hold from a node to b conflicts with it and with the statements that place the node in the extension of C. Only a lift that holds unless excepted gives way to statements about narrower concepts.

**13.43** *Theorem (12.3, 13.4).* Prescribing, forbidding and pointing to are the lifts of calling for, barring and suggesting.

**13.5** *Definition.* A **frame** is a concept whose instances each have exactly one value for each of two or more of its properties (7.0), its **slots**. Things **fill** a frame when an instance of the frame has them as its values.

*Example. Giving is a frame with three slots: the giver, the gift and the one given to. Ann gives Bo a book when an instance of giving has Ann, the book and Bo as its values.*

**13.51** *Theorem (1.1, 4.2, 4.4, 13.5).* A relation holds from one thing to a thing (1.1), so no edge relates three (4.2). A frame relates any number, and in a tapestry each instance of a frame is a node (4.4), about which statements can be made as about any node: when it happened, why, who says so.

## 14. Time

**14** Moments lie on timelines and are ordered by earlier than; a period is the moments from a start to a finish; what holds for a while is an instance of a frame with a period slot; and every statement is made at a moment, so a record can be read as of any moment.

This section adds one primitive and three axioms to the counts in section 10.

**14.0** *Primitive.* A **moment** is a point in time, and a **timeline** is a line of moments. Of two moments on one timeline, one may be **earlier than** the other.

*Example. The moment Spot was born is earlier than the moment he first barked. A story has a timeline of its own, on which the hero's wedding may be earlier than the journey.*

**14.01** *Axiom.* Earlier than chains (1.22), and no moment is earlier than itself.

**14.02** *Axiom.* Earlier than holds only between moments of one timeline. Of two different moments of one timeline, one is earlier than the other.

**14.03** *Theorem (1.24, 14.01).* Earlier than has no loops. A loop of moments would, by chaining, make its first moment earlier than itself.

**14.04** *Definition.* **Later than** is the inverse (13.1) of earlier than.

**14.1** *Definition.* A **period** is a set (2.0) of moments of one timeline: those that are neither earlier than one moment, the period's **start**, nor later than another, its **finish**, where the start is not later than the finish.

*Example. The year 2010 is a period of the calendar's timeline. Its start is the first moment of its first day, and its finish the last moment of its last day.*

**14.11** *Definition.* A period p **precedes** a period q when the finish of p is earlier than the start of q. Among some periods, p **immediately precedes** q when p precedes q and none of them is preceded by p and precedes q.

*Example. Boiling water, then pouring it: among the periods of the steps, the boiling's period immediately precedes the pouring's.*

**14.12** *Theorem (14.02, 14.1, 14.11).* Two periods of one timeline share a moment, or one of them precedes the other.

**14.2** *Definition.* A **period slot** is a slot (13.5) whose values are periods. An instance of a frame **spans** its value for a period slot.

*Example. Living somewhere is a frame with three slots: who lives, where, and when, which is a period slot. Ann's living in Paris spans the period from 2010 to 2015.*

**14.21** *Theorem (4.2, 13.5, 14.2).* An edge claims that a relation holds from one node to a node, and says nothing of when. An instance of a frame with one period slot says when its values are related: during the period it spans.

**14.3** *Axiom.* Every statement is made at one moment, its **moment of making**. The moments of making of the statements on one record lie on one timeline.

**14.31** *Definition.* A record **as of** a moment is the set of the statements on it whose moment of making is not later than that moment. An observer's view as of a moment is the set of the statements of the view that are in the record as of that moment.

**14.32** *Theorem (4.05, 4.52, 14.31).* As of two moments, a set node may stand for two different sets, since statements made between them may place further nodes in its set.

**14.33** *Observation.* As of two moments, the schema that a concept node's schema node stands for may differ.

*Case. An author's dog node has a schema that asks each dog for a name. At a second moment, the author adds a statement that it also asks for an owner. As of the first moment the schema asks for a name, and as of the second for a name and an owner. Either the dog node has come to stand for another concept (3.11), or the first schema left a condition out (7.21). The record as of each moment shows what was asked then. Which of the two readings holds is a judgement (3.01).*

## 15. Conditions

**15** A condition can have a node, which a condition-of edge puts in a concept's intension; a condition that a relation hold to a thing makes the relation's lift hold because of what the concept asks for; and a statement that a concept's conditions are complete lets subsumption be read from them, while only statements place a node.

This section adds terms and changes none of the counts in section 10.

**15.0** *Definition.* A **condition node** is a node that stands for a condition (3.02). For short, **the condition of** a condition node is the condition it stands for. A **condition-of** edge runs from a condition node to a concept node. It claims: the condition of the source is in the intension of the concept of the target. Tapestry has no name for the type yet.

*Example. One condition node stands for being kept by a person. A condition-of edge from it to the pet node claims that being kept by a person is one of pet's conditions. A condition node may state its condition in words alone, as one that says "is cared for as a companion" does.*

**15.01** *Theorem (1.41, 15.0).* A condition node is not a condition.

**15.02** *Theorem (3.1, 15.0).* The conditions that accepted condition-of edges give a concept node are part of the intension of its concept. Nothing requires them to be all of it.

**15.1** *Definition.* A condition node is **relational** when its content names a relation node (13.0) and a second node. It then stands for the condition met by exactly the things from which the relation of the first holds to what the second stands for.

*Example. A relational condition node names the lives-in node and the Paris node. It stands for the condition met by whatever lives in Paris.*

**15.11** *Theorem (3.1, 3.27, 13.4, 15.1).* If the condition of a relational condition node, with relation R and a second node that stands for b, is in the intension of a concept C, the lift of R holds from C to b. Every instance of C meets every condition of C (3.1, 3.27), whichever things the instances are.

**15.12** *Observation.* The converse fails. The lift of a relation may hold from C to b while no condition in the intension of C asks for that relation to b.

*Case. Let every pet of Alice eat fish. The lift of "eats" holds from pet of Alice to fish. Eating fish is no condition of being a pet of Alice: a pet she takes in next week need not eat fish. As in 6.23, the lift is true only because of which things are instances.*

**15.2** *Definition.* A statement that a concept node's conditions are **complete** claims that its concept has no conditions but those that condition-of edges to the node give.

**15.21** *Theorem (3.1, 15.2).* Where an observer accepts that a concept node's conditions are complete, a thing satisfies its concept, for that observer, exactly when it meets each of those conditions.

**15.22** *Theorem (3.3, 15.2).* If a concept node's conditions are complete, and each of them is a condition of the concept of a second node, the concept of the first subsumes the concept of the second.

*Example. Let pet's conditions be complete: being an animal, and being kept by a person. Pet dog asks for both, and for being a dog. So pet subsumes pet dog, and pet dog is a kind of pet (3.3).*

**15.23** *Theorem (3.01, 4.5, 7.2, 15.21).* Complete conditions do not make membership computed. Whether a node meets a condition is judged, as satisfying is (3.01), unless the condition is checkable (7.2). In a tapestry a node is an instance only when accepted statements place it (4.5). A procedure that finds that a node meets every condition yields something an author may state. The node is placed once that is stated, and the statement is that author's.

## 16. Kinds

**16** A kind-of edge states that one concept is a kind of another, which claims more than a propagation edge; an observer who accepts it accepts the class threads its truth entails; and a concept that has satisfying another among its conditions is a kind of it.

This section adds one axiom here and one requirement, 5.44, to the counts in section 10.

**16.0** *Definition.* A **kind-of** edge runs from a concept node to a concept node. It claims: the concept of the source is a kind of the concept of the target (3.3). Tapestry has no name for the type yet.

*Example. A kind-of edge from the Irish setter node to the dog node claims that Irish setter is a kind of dog.*

**16.01** *Theorem (3.31, 3.32, 5.6, 5.61, 16.0).* A kind-of edge from M to N claims more than a propagation edge from the superset of N to the superset of M. If the kind-of edge is true, so is the propagation edge. The converse fails.

**16.02** *Theorem (3.31, 6.23, 16.0).* What a kind-of edge claims holds over any set, because of what the two concepts ask for. A propagation edge with no kind-of edge beside it may be true only because of which things are instances (6.23).

**16.1** *Theorem (3.01, 3.31, 5.43, 16.0).* An observer who accepts a kind-of edge from M to N, and a class thread from M to a node, accepts a class thread from N to the node as well. Otherwise the observer would judge by 3.31 that the node is an instance of the concept of N, and by 5.43 that it is not, and for one observer the question is definite (3.01). Requirement 5.44 asks that such a class thread be stated.

**16.2** *Axiom.* If the condition of satisfying a concept C is in the intension of a concept D, every condition of C is in the intension of D.

**16.21** *Theorem (3.3, 16.2).* If satisfying C is a condition of D, C subsumes D, and D is a kind of C.

*Example. Being an animal, which is the condition of satisfying animal, is a condition of cat. Every condition of animal is then a condition of cat (16.2), so cat is a kind of animal.*

**16.3** *Theorem (3.3, 15.2, 16.0).* Where an observer accepts that the conditions of a concept node N are complete, a kind-of edge from M to N is true, for that observer, exactly when each of those conditions is a condition of the concept of M.

## 17. Nodes for one thing

**17** A same-as edge claims that two nodes stand for one thing; a relation that reads through nodes is then claimed of that thing whichever of the nodes its edges use; and an observer who takes two concept nodes to stand for one concept takes their class threads to reach the same nodes.

This section adds terms and changes none of the counts in section 10.

**17.0** *Definition.* A **same-as** edge runs from a node to a node. It claims: the two nodes stand for one thing (1.4, 1.12). Tapestry has no name for the type yet.

*Example. A bootstrap reads an email from Ann Lee and a note that mentions "A. Lee", and makes a node for each. A same-as edge between the two nodes claims that they stand for one person.*

**17.01** *Theorem (1.12, 1.13, 13.1, 17.0).* The relation that a same-as edge claims is its own inverse (13.1), and it chains. If a and b stand for one thing, so do b and a, and if b and c stand for one thing as well, so do a and c.

**17.02** *Theorem (9.41, 17.0).* Between two concept nodes, a same-as edge claims what an import edge claims: that they stand for one concept. An import edge is drawn between two authors' nodes, and its author is the author of its source (9.41).

**17.1** *Definition.* A relation **reads through** nodes when an edge of its type from a node to a node claims that the relation holds from what the first node stands for to what the second stands for (4.41).

*Example. "Lives in" reads through nodes: an edge of that type from the Ann node to the Paris node claims that Ann lives in Paris. "Was made by", which holds from a node to its author (4.11), does not.*

**17.11** *Theorem (17.0, 17.1).* Where two nodes stand for one thing, an edge of a relation that reads through nodes, from or to either of them, claims what the same edge from or to the other would claim.

**17.12** *Theorem (7.0, 9.03, 17.11).* Let a property read through nodes. Two edges of that property, one from each of two nodes that stand for one thing, to values that are not one thing, conflict with the same-as edge. The property holds from one thing to at most one value (7.0).

*Example. One node for Ann gives her birth year as 1980, and another gives 1982. A same-as edge between them conflicts with the two, and an observer accepts at most two of the three statements.*

**17.2** *Observation.* A same-as edge places nothing.

*Case. The Ann node is placed in the extension of client by a class thread, and the A. Lee node is placed in no concept. A same-as edge between them claims that they stand for one person. Its claim entails of no node that it is an element of an extension, so the A. Lee node is still an instance of no concept (4.05, 4.5).*

**17.3** *Theorem (3.01, 5.43, 17.02).* An observer who accepts that two concept nodes stand for one concept, by an import edge or a same-as edge, and who accepts a class thread from one of them to a node, accepts a class thread from the other to that node as well. Otherwise the observer would judge, by 5.43, that the node is an instance of the one concept and that it is not, and for one observer the question is definite (3.01). Requirement 5.44 asks that such a class thread be stated.

## 18. Existential conditions and edge ends

**18** A relational condition can ask for a relation to some thing that satisfies a concept, on the record or off it; and a relation may read through nodes at one end of its edges and not at the other.

This section adds terms and changes none of the counts in section 10. It amends the middle clause of the axiom 4.4, the definition 11.01, and the example under 15.1.

**18.0** *Definition.* A relational condition node (15.1) whose second node is a concept node is **existential** when its content says so. It then stands for the condition met by exactly the things from which the relation of its relation node holds to some thing that satisfies the concept of the second node.

*Example. An existential condition node names the eats node and the meat node. It stands for eating some meat: the condition met by whatever eats something that satisfies meat.*

**18.01** *Theorem (4.4, 18.0).* The thing an existential condition reaches need not be on record. A concept may admit things off the record (4.4), and the condition asks only that something satisfying the concept stand at the far end of the relation.

**18.1** *Definition.* A relation **reads through at its source** when an edge of its type claims that the relation holds from what the edge's source stands for. It **reads through at its target** when the edge claims that the relation holds to what the edge's target stands for.

*Example. A termination edge claims that its target is an element of the set its source stands for (5.3). Its relation reads through at its source and not at its target: the element is the target node itself.*

**18.11** *Theorem (17.1, 18.1).* A relation reads through nodes (17.1) exactly when it reads through at its source and at its target.

**18.12** *Theorem (17.0, 18.1).* Where two nodes stand for one thing, an edge of a relation that reads through at its source claims, from either node, what the same edge from the other would claim. The same holds at the target, for an edge to either node.

## 19. Contexts

**19** A statement may claim what holds in a context, such as a story, a plan, a belief or a supposition, and then claims nothing outright; within one context the treatise's lines hold as they do outright, on the same nodes, and statements of different contexts never contradict each other.

This section adds one primitive and two axioms to the counts in section 10. It amends the axiom 4.03 and the definition 4.32, and rewords the theorem 17.01, so that "holds in" keeps one meaning.

**19.0** *Primitive.* A **context** is something that has things so, whether or not they are so: a story, a plan, a belief, a supposition. What a context has so **holds in** it.

*Example. In a bedtime story, Spot talks. That Spot talks holds in the story. Spot does not talk.*

**19.01** *Axiom.* Whatever is entailed (1.21) by what holds in a context holds in it too. No relation both holds and does not hold in one context from one thing to a thing. A context may leave the question open, so that neither holds in it.

*Example. The bedtime story never says whether Spot wears a collar. In the story he neither wears one nor goes without one.*

**19.1** *Definition.* A statement that claims something in a context (4.03) is **made within** that context. A statement made within no context is made **outright**. Things are so outright when they are so, whatever any context has.

**19.11** *Theorem (1.2, 4.03, 19.1).* A statement made within a context is true exactly when things are so in the context as it claims. It says nothing of whether they are so outright.

*Example. A statement made within the bedtime story claims that Spot talks. It is true, and Spot does not talk.*

**19.12** *Theorem (4.03, 9.01, 19.1).* Two statements contradict each other only when both are made outright or both within one context. A statement made within a context contradicts no statement made outright, and none made within another context.

*Example. "Spot talks", made within the bedtime story, and "Spot does not talk", made outright, do not contradict each other. Both are true.*

**19.2** *Definition.* An **edge in a context** is a claim that a named relation holds in the context from one node to a node. The **graph of** a context is the graph (4.3) whose nodes are the nodes of a tapestry, and whose edges are the edges in the context that the statements of the tapestry claim or entail, together with the tapestry's initiation edges (5.1) and kind-of edges (16.0), each taken in the context. The edges of the tapestry itself (4.32) are the edges claimed outright.

**19.21** *Axiom.* What the lines from 4.05 to the end of section 18 say of a tapestry's edges, and of the nodes those edges place, holds of the graph of any one context, with each claim taken in the context. What they say of nodes, authors, records and moments of making does not change: a statement made within a context is still made by its author, at its moment of making, in the content of a node on record.

*Example. Talking dog is a concept, and outright its extension is empty (3.22). A class thread made within the bedtime story places Spot in its extension in the story. Outright no class thread places him there, and he is no instance of it.*

**19.22** *Theorem (19.2).* The graph of every context has the nodes of the tapestry. A node used within one context is the same node within every other, and outright.

*Example. Bo believes that Ann's shop opens on Sundays. It does not. One node stands for the shop. That it opens on Sundays holds in Bo's belief and not outright.*

**19.23** *Theorem (9.03, 9.12, 19.01, 19.11, 19.21).* Statements made within one context cannot all be true when their claims entail that a relation both holds and does not hold in it, since 19.01 rules that out. They then conflict (9.03), and an observer accepts no statements that conflict (9.12). Two sources that disagree about what holds in one story conflict, as two that disagree about what is so outright do.

**19.24** *Theorem (16.01, 19.2, 19.21).* Where a kind-of edge from M to N is true, the propagation edge from the superset of N to the superset of M is true in every context. The kind-of edge is in the graph of every context (19.2). Within each, its truth entails the propagation edge's (16.01).

*Example. Irish setter is a kind of dog. In the bedtime story too, everything that is an Irish setter is a dog.*

**19.25** *Observation.* A propagation edge with no kind-of edge beside it may be true outright and false in a context.

*Case. Every dog at the shelter is vaccinated, so the set of all vaccinated animals includes the set of all shelter dogs. No kind-of edge runs between the two concepts (6.23). In a story, a dog arrives at the shelter that no one has vaccinated. In that story, the edge is false.*

**19.3** *Theorem (1.3, 4.41, 9.0, 19.0).* A context is a thing, so a node may stand for it, and statements made outright may say who made a plan, when a story was told, or whose a belief is.

**19.31** *Observation.* A context may be one that another context has.

*Case. In the bedtime story the cat believes that Spot is asleep, and Spot is awake. The story gives the cat a belief, which is a context of its own. Spot's being asleep holds in the cat's belief, and does not hold in the story.*

**19.4** *Theorem (12.0, 12.01, 19.11, 19.21).* Know-how stated within a context is what holds in that context. A prescription edge in a story claims what the story has its things call for. It claims nothing of what they call for outright, and nothing of what whoever told the story judges they call for (12.01).

*Example. In the bedtime story, a shoe left on the floor calls for hiding it under the bed. Outright it calls for no such thing.*

**19.5** *Observation.* A statement made within a plan can be settled before the moments it is about.

*Case. On Monday Ann makes a plan that has Spot walked at six on Friday. On Monday a statement made within the plan, that Spot is walked at six on Friday, is true already, since the plan has it so (19.11). Whether Spot is walked at six on Friday, outright, is settled on Friday.*

**19.6** *Theorem (4.03, 4.05, 4.5, 19.0, 19.1).* What a source supposes for an example can be stated within a supposition. Such statements claim nothing outright, so they place nothing outright, and a tapestry's extensions are the same with them as without them.

*Example. A note says: say a dog called Rex chews a shoe. Within that supposition Rex is a dog and chews a shoe. Outright, Rex's node can be an instance of a concept such as supposed thing, so that it is no orphan (8.21), and no class thread made outright places it in dog's extension.*

## 20. Branches and calendars

**20** Branches of one course of events are contexts on one timeline; a calendar divides a timeline into units, by which periods are counted; and a frame may have more than one period slot.

This section adds terms and changes none of the counts in section 10. It amends the theorem 14.21.

**20.0** *Observation.* Two branches of one course of events can be two contexts on one timeline.

*Case. Ann's plan for Saturday has two branches: the museum if it rains, and the park if it does not. Each branch is a supposition the plan has (19.31). The museum visit holds in the first and not in the second. Both visits are on the calendar's timeline, on the same Saturday.*

**20.1** *Definition.* A **calendar** on a timeline is a set of periods of the timeline, its **units**, no two of which share a moment.

*Example. The days are a calendar on the timeline of 14.1's example, and so are the years. The year 2010 includes 365 of the days and one of the years.*

**20.11** *Theorem (14.12, 20.1).* Of two different units of one calendar, one precedes the other. Two periods of one timeline share a moment or one precedes the other (14.12), and two units share none.

**20.2** *Definition.* A period is n **units long** in a calendar when it includes (2.4) exactly n of the calendar's units, and each of its moments is an element of one of them. Some periods, no two of which share a moment, are n units long **in all** when their numbers of units, counted one period after another, come to n.

*Example. The period from the start of 2010 to the end of 2014 is five units long in the calendar of years: it is five years long. Ann worked at the bakery for that period and again from the start of 2020 to the end of 2024. Her years of service are ten years long in all.*

**20.21** *Definition.* In a calendar, a unit q is n **units after** a unit p when p precedes q and exactly n − 1 of the calendar's units are preceded by p and precede q. Then p is n **units before** q.

*Example. In the calendar of years, 2015 is five units after 2010.*

**20.22** *Observation.* Two sources can disagree about how the units of two calendars line up, and then their statements conflict.

*Case. A diary numbers the days of a holiday from day 1. One note says that day 1 is 3 August, and another that it is 4 August. A same-as edge (17.0) runs from the day 1 node to each date's node. By 17.01 the two dates would then be one period. With the statement that 3 August precedes 4 August, which reads through nodes (17.11), that would make a period precede itself, which no period does (14.01, 14.1). So the statements conflict (9.03).*

**20.3** *Observation.* A frame may have more than one period slot.

*Case. Sending a parcel is a frame whose slots are the sender, the parcel, the one it is sent to, when it is sent and when it arrives. The last two are period slots. A parcel sent in May and delivered in June fills both, and the frame relates its values during no one period.*

## 10. What is chosen, not deduced

The system rests on 14 primitives and 35 axioms, and a tapestry is well-formed when it fulfils 9 requirements. Everything else is a definition, a convention, or is entailed.

### The primitives

Thing (1.0), relation (1.1), sentence (1.2), standing for (1.4), set (2.0), concept (3.0), judgement (3.001), procedure (3.002), condition (3.02), statement (4.0), record (4.06), calling for (12.0), moment, timeline and earlier than (14.0), and context and holding in (19.0).

### The axioms

| Group | Axioms | Where they come from |
| --- | --- | --- |
| Things, relations and sets | 1.11, 1.3, 1.41, 2.1, 2.3, 2.32 | Ordinary logic and set theory |
| Concepts | 3.01, 3.11, 3.12 | The logic of intension and extension. 3.01 is added to leave room for observers |
| Statements and nodes | 4.01, 4.02, 4.03, 4.11, 4.33, 4.4 | This treatise. 4.02 follows the fifth claim of the team's model. Section 18 widened the middle clause of 4.4, so that a concept may admit things off the record. Section 19 widened 4.03, so that a statement may claim what holds in a context |
| Stated membership, implicit edges, copies | 4.23, 4.5, 4.61, 5.43 | Tapestry's normalization document and its account of duality |
| Well-formedness is not compulsory | 8.01 | The normalization document, on intended violations |
| Observers and trust | 9.0, 9.12, 9.13, 9.21, 9.22, 9.32, 9.4 | The five claims of the team's model. 9.12 is added here |
| Know-how | 12.01, 12.03 | This treatise. 12.03 is the old principle that what should be done can be done, taken for everything one thing calls for at once |
| Time | 14.01, 14.02, 14.3 | The order of time. 14.3 is added here |
| Kinds | 16.2 | This treatise |
| Contexts | 19.01, 19.21 | This treatise |

### What the axioms serve

The problem at the head of this treatise has three parts. People have to agree on what a word means and which things fall under it. No one among them is in charge. And the means have to be few.

The axioms of sections 1 and 2 come from ordinary logic and set theory, and 3.11 and 3.12 from any account of concepts. They serve no part of the problem in particular. The rest are Tapestry's own.

| Axiom | Serves | How |
| --- | --- | --- |
| 3.01 | No one in charge | Whether a thing satisfies a concept is left to each observer, so no answer is given for all of them |
| 4.01, 4.11 | No one in charge | With no authority to vouch for a statement, an observer weighs it by who made it (9.2). So each statement and each node has one author |
| 4.02 | No one in charge | If making a statement made it true, whoever spoke would decide |
| 4.03 | Agreement | People who disagree have to be able to say so. A statement may deny as well as affirm, and may say what a story, a plan or a belief has so without claiming it |
| 4.23 | None directly | It keeps the record small. An edge gets a node of its own only when the edge itself is to be judged |
| 4.33 | None directly | It makes a tapestry something that can be gone through to the end. The loops of section 8 rest on it (8.3, 8.34) |
| 4.4 | Agreement | Every set in a tapestry is a set of nodes on record, so two observers can compare their extensions (9.51) |
| 4.5 | No one in charge | A procedure that worked out from a node's content whether it is a dog would settle the question for everyone. Membership is left to statements, which each observer accepts or not |
| 4.61 | None directly | Each edge is decided once. A copy that has fallen out of date is remade and settles nothing |
| 5.43 | Few means | One form places a node. Every observer reads every author's placing the same way, and there is one form to take up |
| 8.01 | No one in charge | To keep a malformed statement out, someone would have to be the one who refuses it. Failures are reported, and each observer deals with them |
| 9.0 | No one in charge | No one can stop a statement being made |
| 9.12 | Agreement | A view that affirmed and denied one thing would give no answer to agree with |
| 9.13 | No one in charge | Accepting is done by each observer and holds for that observer alone |
| 9.21 | No one in charge | A degree of trust that someone assigned would make that someone the authority. It is worked out from what authors say of one another |
| 9.22 | No one in charge | A view rests on the record and on the observer's own trust, and on nothing else |
| 9.32 | No one in charge | No observer's view is the answer for the rest |
| 9.4 | Agreement | Two authors make two nodes. For the two authors to agree, the nodes have to be able to stand for one concept |
| 12.01 | No one in charge | What a thing calls for is left to each observer, as membership is (3.01) |
| 12.03 | Agreement | Know-how that asked for acts that cannot all be done would give no answer to follow, or to agree with |
| 14.01, 14.02 | None directly | They make time a line, so that periods can be compared |
| 14.3 | Agreement | Observers who compare their views need to know what was said by when |
| 16.2 | Few means | A genus stated as one condition brings all of its conditions, so none need stating twice |
| 19.01 | Agreement | A context that had one thing both so and not so would give nothing to agree on, and a source that disagreed with itself about a story could not be found out |
| 19.21 | Few means | What works outright works in a context, so stories, plans and beliefs need no means of their own |

An axiom that serves no part of the problem, and that no theorem rests on, is one the system could do without.

### The requirements

| Requirement | What it demands | Its number in Tapestry's normalization document |
| --- | --- | --- |
| 5.11 | One initiation edge, and so one superset, for each concept node | 1 |
| 5.44 | A class thread to every node that statements place in a concept's extension | None |
| 8.1 | One address for each node | 7 |
| 8.21 | No orphans | 3 |
| 8.24 | Every superset an instance of the meta-concept named "superset" | 5 |
| 8.25 | Every concept node an instance of the meta-concept named "class thread header" | None |
| 8.4 | Every node that is placed in a concept's extension meets the schema kept with the concept | 4 |
| 8.5 | At most one schema node for each concept node | 11 |
| 8.51 | Short names unique for each author | 10 |

### Results that are entailed, not assumed

- A concept has no elements and no subsets, and "subset of a concept" is meaningless (3.26, 3.34).
- Among paths of class-thread edges, only a class thread places a node in an extension (5.42).
- Every instance of a concept is valid for it (7.23). The normalization document demands this as its item 4. Here it follows once the conditions of a schema are counted among the concept's, and the requirement is kept for what is stated (8.4).
- Where a node does not meet a schema, the schema-of edge and the statements that place the node are not all true (7.25), and no observer accepts them together (9.35).
- The requirement against orphans entails a loop of concept nodes. The requirement that every concept node be an instance of one meta-concept (8.25) entails a loop of one node, which Tapestry's documents call the "class thread anomaly" (8.3, 8.31). The normalization document demands exactly one such loop, as its item 9. Here at least one is entailed, and nothing excludes more.
- The superset of the meta-concept named "superset" is an element of the set it stands for (8.33). Tapestry's documents do not mention this.
- If every edge were explicit there would be a loop of termination edges (8.34). According to the documents the regress would never end. In a finite tapestry it ends in a loop.
- The extension of a concept is relative to a view (9.31). No axiom claims it directly.
- An import, if true, entails inclusion in both directions (9.42). The documents draw one.
- A thing that bars a concept does not call for it (12.11), so statements that ask for an act and bar it conflict.
- Suggesting places nothing (12.21). A sign calls for considering a concept and makes nothing its instance.

### Where the wording departs from Tapestry's documents

| Word | In the documents | Here |
| --- | --- | --- |
| concept | Three meanings: the header node, the concept graph, the full concept | The rule only. The others are "concept node" and "concept graph" |
| element | Used of a concept: "an individual instance of a concept". `CONCEPTS.md` treats "element" and "instance" as one word | Used of a set only. Of a concept, "instance" |
| superset | Both a node and a relation (`IS_A_SUPERSET_OF`). In `CONCEPTS.md`, the set itself: "the set of everything a concept describes" | The node only. The set is the "extension", and the relation is "includes" |
| set | A sort of node | The mathematical set. The node is a "set node" |
| list | A decentralized list: the nostr form of a concept, made of a header and its items | Not a term here. Things collected without order are a set (2.0), and things taken in order are a sequence (1.24). The word is left to the document for the nostr implementation |
| property, schema | One name for the node and for what it stands for | "Property" and "property node", "schema" and "schema node" |
| rule | A numbered item of the normalization document | "Requirement". "Rule" is kept for a concept |
| implicit, explicit | Said of relationships | Said of edges, in the same sense |
| tapestry | In the glossary, a graph that passes normalization. In the Bible and the graph-operations notes, one chosen collection of integrated concepts | The graph drawn from one record (4.32). The stricter sense is "well-formed" |
| concept graph | In the glossary, one concept's. In the Bible and the graph-operations notes, also the whole graph of one installation | One concept node's only (5.5) |
| integration by element | In `CONCEPTS.md` the example is a plain element: Spot in Irish setters | A termination edge that integrates two concept nodes (6.12) |

### Choices made where the documents are silent

1. An edge is a claim and not a statement, so an implicit edge needs no author of its own (4.2, 4.22).
2. Every node has one author, and its content is that author's statements (4.11). The documents assume it without stating it.
3. A statement may deny as well as affirm (4.03), and no view has statements that conflict (9.12). Conflict covers more than two statements that contradict each other (9.03).
4. Trust is a degree and not a relation that holds or fails (9.2). It is settled together with acceptance (9.23).
5. Acceptance may depend on every statement of the tapestry, and not on the author of one statement alone (9.22).
6. An observer adopts one concept node among those judged to stand for one concept (9.5).
7. Subsumption is defined by sets of conditions (3.3), and not by entailment, which is more general and harder to follow. A tapestry states it only by a kind-of edge (16.0), and a propagation edge claims less (5.61).
8. The conditions of a schema are among its concept's conditions (7.21), so every instance is valid (7.23). Meeting the schema still makes no node an instance: membership is stated (4.5).
9. Words are told apart by their letters in order, and not by what they mean. So one lexicon entry may be an entry for two concept nodes (11.02), and an instance of two parts of speech (11.33).
10. Calling for is a primitive (12.0), so what should be done is never computed from what is (12.02). Statements unless excepted give way only to narrower concepts (12.41). Two that meet at one thing, neither narrower than the other, conflict until a statement about a concept narrower than both settles it (12.43).
11. A relation has two places (1.1), and three or more things are related by a frame, whose instances fill its slots (13.5).
12. Time is a line of moments on each timeline (14.0, 14.02). Edges and membership say nothing of when (14.21), and what holds for a while is an instance of a frame with a period slot (14.2).
13. Conditions can be on record (15.0). A statement that a concept's conditions are complete (15.2) lets an observer judge membership from them and read subsumption (15.21, 15.22). Membership is still stated (15.23).
14. A concept that asks for satisfying another asks for all that the other asks (16.2), so a genus stated as a condition makes the concept a kind of it.
15. Two nodes may be stated to stand for one thing by a same-as edge (17.0). It places nothing (17.2), and only relations that read through nodes pass across it (17.11).
16. A condition may ask for a relation to some thing that satisfies a concept, on the record or off it (18.0, 4.4), and a relation may read through nodes at one end only (18.1).
17. A statement may claim what holds in a context, and then claims nothing outright (4.03, 19.1). Within one context the lines hold as they do outright, on the same nodes (19.21, 19.22), and statements of different contexts do not contradict each other (19.12). A concept's superset and its kinds are the same in every context (19.2, 19.24).
18. Branches of one course of events are contexts on one timeline, not timelines that branch (20.0). Time is counted in a calendar's units (20.1, 20.2).

### What is left open

1. Subsumption has an edge, the kind-of edge (16.0). An observer who accepts one accepts the class threads its truth entails (16.1), and 5.44 asks that they be stated. An import (9.41) also entails inclusion; item 2 covers it.
2. An observer who accepts an import takes the class threads of both nodes to reach the same nodes (17.3), so both inclusions of 9.42 are meant, and 5.44 asks that both be stated. Tapestry's documents draw one. Import and supersession are described in the normalization document only: no wire format is specified for either, and the reference implementation has neither.
3. Nothing requires vertical and horizontal edges to agree. "Spot is an instance of Irish setter" and "Spot's value for breed is the Irish setter node" can be stated independently.
4. A concept node's schema may differ as of two moments (14.33). Whether the node has then come to stand for another concept (3.11), or one of the schemas was wrong or left a condition out, is a judgement. The text does not say which.
5. The method (9.21 to 9.23) lies outside the treatise. So does the way an observer comes to accept only some of a group of statements that conflict (9.03): where a placed node does not meet a schema, whether the class thread or the schema-of edge is given up (9.35).
6. Tags are not treated. A tagging is a statement by an author about a node. Whether it is a termination edge or an edge of a type of its own is not settled here.
7. The documents name a third way of integrating concepts, by shared properties. It is not treated.
8. The documents have two further types of edge between nodes of different authors: one node deferring to another's definition, and one node made from another. Both are further along than import and supersession: the first has a draft specification, and the second is built. Neither is treated.
9. The documents conjecture that, in a well-formed tapestry, the edges and the copies determine each other completely. It is unproved, and only 4.61 is used here.
10. What a node stands for outside the record (4.41) is not treated, beyond whether two nodes stand for one thing (17.0).
11. No wire format is given. How statements become signed events is for the protocol specifications.
12. Tapestry's documents make a node a concept node by its place in the graph: it is the source of an initiation edge. Here, that a node stands for a concept is taken as given (4.13), and 5.11 then requires the edge.
13. In Tapestry's data, a value for an enumerated property is the name of a node. Here the value is the node itself (7.32).
14. Tapestry's normalization document has four more numbered items that are not requirements here. Items 2 and 6 are about wire data, item 8 is what 9.4 to 9.5 treat, and 8.31 departs from item 9. A new rulebook is being drafted in the graph-operations notes, and section 8 is to be checked against it once it settles.
15. Which concepts are parts of speech is not settled. This section gives four: noun, verb, adjective and adverb (11.3). Words such as "the", "she", "of" and "and" fit none of the four, and English grammar gives them parts of speech of their own.
16. Nothing here requires one entry for each word. Two authors may make entries that stand for one word, as they may make concept nodes that stand for one concept (9.4). How a lexicon treats two such entries is not settled.
17. Subject and object are defined for statements (13.2), not for sentences. Which word of a sentence names a statement's subject is a matter of grammar, which is not treated.
18. A word here is its letters in order, so "eat", "eats" and "ate" are three words, each with an entry of its own, and a lexicon of base words does not suffice for "Spot eats". Grammar joins them as forms of one word. That relation is not treated. Nor is whether a capital is the same letter as its small form, which decides whether "Work" and "work" are one word.
19. Steps in order are acts whose periods immediately precede one another (14.11). A relation saying of two concepts of acts that one is followed by the other is not defined here.
20. Goals: what an act is for, and which goal comes first when two compete. Priority between two concepts that meet (12.43) is left to them.
21. Whether a statement unless excepted is read in the view of whoever accepts it. Its claim stays the same, but the exceptions are the view's, so which things it reaches changes from view to view (12.41).
22. A relation from a thing to a concept, as in "Spot chases cats", holds to the concept. A relation to some thing that satisfies a concept is what an existential condition asks for (18.0). Beyond that, what it says of things off the record is part of item 10.
23. A condition node's content names its relation node and second node, or states its condition in words (15.0, 15.1). How it does so is for the wire formats (item 11).
24. Whether an edge's type must name a relation node (13.0), as the graph rule `relationship-type-allowed` requires of the owner's and admins' writes, is for the check of item 14.
25. A record keeps the moment of making that a statement's author states, which may be false (4.02). How a wire format records it, and whether an observer trusts it, is for item 11.
26. A statement made within a plan is settled when the plan is made (19.5). Statements made outright about moments that have not come yet, such as a forecast's, are true or false as any are (1.2), but nothing on record can settle them before those moments. How a view treats such a statement until then is not settled.
27. An observer's view as of a moment (14.31) is judged now. What the observer accepted at that moment is on record only where they stated it, as a stated degree of trust is (9.24).
28. A concept known from its cases rather than its conditions, whose instances share no one list of conditions, as Wittgenstein said of games, can have no true statement that its conditions are complete (15.2). How a tapestry states such a concept beyond its instances is not settled.
29. Whether an observer who accepts that two nodes stand for one thing must place both in the same concepts (17.2), and from which of them the observer reads the thing, as adoption does for concept nodes (9.5), is not settled. Merging two nodes into one is an operation on the record, which this treatise does not treat.
30. Whether anything else that holds outright also holds in a context that says nothing of it, as a town's country holds in a story set there, is not settled. A concept's superset and its kinds are the same in every context (19.2, 19.24), and a propagation edge with no kind-of edge beside it need not be (19.25). 19.01 carries into a context only what holds there already, and what that entails.
31. A belief here holds whatever it entails and nothing that conflicts (19.01). People believe less than that, and sometimes believe things that conflict. How a tapestry states such beliefs is not settled.
32. A context that changes, as a story being revised or a plan remade, may be one context whose statements replace one another, or one context for each version. Which is not settled.
33. How sure a source is, as in "perhaps" or "most likely", is not treated. Each of two alternatives can be stated within a supposition of its own (19.6), and nothing here weighs them.
34. How a statement is marked as made within a context, and how a context is named, is for the wire formats (item 11).
35. Lengths that are not a whole number of units, such as half a day or about three weeks, are not treated. Nor is whether a calendar's units are all one length. In the calendar of months, February and July are each one unit.
36. A moment or period known only roughly, as in "the early 1990s", is not treated, beyond its lying in a period that is known.
37. A value can be computed from others, as an age is from a date of birth and a moment, or a year from another year and a number of years after it. Stated on its own, it goes stale when what it was computed from changes. How a tapestry states what a value is computed from is not treated.

## The strict verbs

Each relation joins two sorts of thing and has one verb (1.32). A sentence that uses a verb between sorts its relation does not join is meaningless (1.33). Sorts overlap, so a thing may come under more than one row: a concept is also a thing.

| Between | Verb | Defined at | Type of edge that claims it |
| --- | --- | --- | --- |
| a thing and a thing | stands for | 1.4 | None |
| a sentence and a sentence | entails | 1.21 | None |
| a thing and a set | is an element of | 2.0 | Termination, `HAS_ELEMENT` |
| a set and a set | is a subset of (from the other side: includes) | 2.4 | Propagation, `IS_A_SUPERSET_OF` |
| a thing and a concept | satisfies (from the other side: admits; by way of the extension: is an instance of) | 3.0, 3.27 | A whole class thread |
| a concept and a set | has as its intension | 3.1 | None |
| a concept and a set | has as its extension | 3.25 | Initiation, `IS_THE_CONCEPT_FOR` |
| a concept and a concept | subsumes (from the other side: is a kind of) | 3.3 | Kind-of, with no name in Tapestry yet |
| a thing and a condition | meets | 3.02 | None |
| an author and a statement | makes | 4.0 | None |
| an observer and a statement | accepts | 4.04 | None |
| a property and a concept | is a property of | 7.0 | Property-of, `IS_A_PROPERTY_OF` |
| a set and a relation | is the range of | 7.1 | Enumeration, `ENUMERATES` (to a property node); range-of (to any other relation node), with no name in Tapestry yet |
| a set and a relation | is the domain of | 13.3 | Domain-of, with no name in Tapestry yet |
| a relation and a relation | is the inverse of | 13.1 | Inverse-of, with no name in Tapestry yet |
| a thing and a statement | is the subject of; is the object of | 13.2 | None |
| a moment and a moment | is earlier than (from the other side: is later than) | 14.0, 14.04 | None |
| a period and a period | precedes | 14.11 | None of its own |
| an instance of a frame and a period | spans | 14.2 | A period slot |
| a statement and a moment | is made at | 14.3 | None |
| a statement and a context | is made within | 19.1 | None |
| a condition and a concept | is in the intension of | 3.1, 15.0 | Condition-of, with no name in Tapestry yet |
| a node and a node | stands for the same thing as | 17.0 | Same-as, with no name in Tapestry yet |
| a node and a concept | is valid for | 7.22 | None |
| a tapestry and a requirement | fulfils | 8.0 | None |
| an observer and a concept node | adopts | 9.5 | None |
| a lexicon entry and a node | is an entry for | 11.01 | None |
| a lexicon and a sentence | suffices for | 11.2 | None |
| a thing and a concept | calls for | 12.0 | None |
| a thing and a concept | bars | 12.1 | None |
| a thing and a concept | suggests | 12.2 | None |
| a concept and a concept | prescribes | 12.3 | Prescription, with no name in Tapestry yet |
| a concept and a concept | forbids | 12.3 | Prohibition, with no name in Tapestry yet |
| a concept and a concept | points to | 12.3 | Suggestion, with no name in Tapestry yet |
| a concept node and a concept node | stands for the same concept as; is to be adopted instead of | 9.41, 9.43 | Import, `IMPORT`; supersession, `SUPERCEDES` |

Ten things defined above are not in the table, because each involves more than two things. Statements place a thing in a set (4.05). An instance has a value for a property (7.0). An observer has a degree of trust in an author (9.2). In a view, one concept is narrower than another (12.4), and a concept prescribes, forbids or points to a concept unless excepted (12.41). Things fill a frame (13.5). Among some periods, one immediately precedes another (14.11). A relation holds in a context from one thing to a thing (19.0). A period is a number of units long in a calendar, alone or with others in all (20.2), and one unit is a number of units after another (20.21).

## Documents drawn on

All were read on 10 November 2026, and each is in a public repository. The tapestry-cli documents were last changed in March 2026. Where they differ from the Bible, the Bible is the newer.

- `CONCEPTS.md` in NosFabrica/protocols, branch main, last updated 2 November 2026: "The model in five claims" and "The concept graph's vocabulary".
- `docs/NORMALIZATION.md` in nous-clawds4/tapestry-cli, branch main: the class thread, its eleven numbered items, implicit and explicit relationships, and intended violations.
- `docs/glossary/` in nous-clawds4/tapestry-cli, branch main: class thread, concept, concept header, superset, set, element, property, tapestry, loose consensus and duality.
- `BIBLE.md` in TapestryProtocol/tapestry, branch staging: section 6, the concept graph data model, and section 23, class thread relationships.
- `protocols/drafts/inherit-from.md` in TapestryProtocol/tapestry, branch staging: where import and supersession stand among the relationships between authors.
- `docs/GRAPH_OPERATIONS_DESIGN_HANDOFF.md` in TapestryProtocol/tapestry, branch staging, 7 November 2026: the rulebook being drafted, and the current use of "Tapestry" and "concept graph".
- `tapestry-theory/toc.md` in wds4/tapestry-protocol, branch main: the eighteen headings of the Tapestry Theory.
