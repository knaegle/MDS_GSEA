#!/usr/bin/env python
# coding: utf-8

# ### Importing and quality checks on the data

# In[ ]:


import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

p53_class = pd.read_csv('p53_mutant_class.csv', index_col=0)
data = pd.read_csv('p53_data.csv', index_col=0) # not log transforming this, as Subramanian et al did not
gene_sets = pd.read_csv('gene_set_label_df.csv', index_col=0)



# In[6]:


# are the data rows (indexes) in the same order as the gene_sets columns? 
assert all(data.index == gene_sets.columns)


# In[ ]:


# let's just check are all of the cell lines found in the data?
cells_in_p53 = p53_class.index
cells_in_data = data.columns
# is there any thing non-overlapping in either
if not (set(cells_in_p53) - set(cells_in_data)):
    print("All cell lines in p53 are found in data.")
else:
    print("Some cell lines in p53 are not found in data.")


# In[ ]:


# break the data into two groups, based on p53 mutation status
mutant_cells = p53_class[p53_class['MUTANT'] == 1].index
wildtype_cells = p53_class[p53_class['MUTANT'] == 0].index

data_mutant = data[mutant_cells]
data_wildtype = data[wildtype_cells]


# In[11]:


# example of how to find gene sets related to a type of information
print("Gene sets related to p53:")
print(gene_sets[gene_sets.index.str.contains('p53')].index.tolist())


# example of how to get the gene set based on a specific name
gene_set_of_interest = gene_sets.loc['p53_signalling']
print("Number of genes in p53 signalling gene set:")
print(sum(gene_set_of_interest))

