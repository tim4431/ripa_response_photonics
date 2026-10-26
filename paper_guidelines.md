# Writing papers guideline

## Making Figures

### General guildlines

[Preparing figures - our specifications | Nature research figure guide](https://research-figure-guide.nature.com/figures/preparing-figures-our-specifications/)

### Figure package

Adam's figure making style [https://github.com/AdamLShaw/pubstyle/tree/main](https://github.com/AdamLShaw/pubstyle/tree/main)

### Style and size

Font: Myriad Pro

main text: normal, 7.5

title: bold, 8

ticks: rounded corners

More info see [this](pubstyle.md)

### Library for optics

When drawing optics setup (typically in appendix), we use this [ComponentLibrary](http://www.gwoptics.org/ComponentLibrary/) package, you can directly download from [here](https://www.gwoptics.org/ComponentLibrary/ComponentLibrary_svg.zip)

### Figure caption

**Styling**

title and subfigure caption in `\textbf`

The figure title itself should form a self-coherent story for the readers, not just saying that a shows xxx.



## Writing main texts

### Abstract

The structure of an abstract is as follows: What is the field and why is it important. How are things done today. What did we develop that is new. How does it perform. What comes next/what does it enable.


### Introduction

The structure of the introduction is very much like that of the abstract: what is the problem and why is it important (hard). How was it done previously (software and hardware). What are the shortcomings of those approaches? What is our approach and how does it work? Summary of the structure of the paper ("our paper is organized as follows")


### Wording

Sentences typically shouldn't start with "However" - we do this sometimes in the body text, but when we are trying to make text as concise and tight as possible, it should be avoided in favor of writing that either implies it, or explain it in other ways. Here it can be just be omitted, I think!

"In fact" is usually before a good side / benefit

In general, there is too much focus on the theoretical predictions. It is much more important to start by explaining the features in the data, and only _later_ mention that there is good agreement with a theory curve. Please rewrite with this in mind

Starting by saying that the data agrees with the theory indicates to the reader that you want to convince them that your model of what is happening is correct -- in high profile journals the _assumption_ is that you are right-- otherwise the article wouldn't be in the journal! Your job, in writing, is to convey to the readership what is going on, rather than that _you know what is going on_. Make sense?


### Outlooks

The structure of the outlook should be: (1) what did we show and why is it useful?; (2) where do we see opportunities for improvement that are just broadly beneficial? (3) where do we see synergies and possibilities for extending this technology further in less obvious ways? each of these should be at most one paragraph

I often like the last paragraph to start with a high level description of the technology -- here it would likely be about controlling many pixels fast by frequency multiplexing single control channels. then I just into other places where i see this being useful...


### Misc

Should delete all the commented parts before submitting to arxiv.  Can make a check point so they are saved and easy to find if we want to.


## Review

In the end, every question raised by a referee will require a modification to the manuscript or supplement. Mostly to the main text of the manuscript. Our goal is to directly address all of their concerns.

The referee is always right, even when they are wrong. This means that either they have found a factual/structural/stylistic imperfect in our paper, and we should modify things, or their confusion/dissatisfaction tells us something of value about what a typical reader might think, and we make a change to address that. Whenever possible we do *not* go directly against the referee- we can gently correct them if they are incorrect, but we still need to learn something from the feedback and make a change that reflects that.

