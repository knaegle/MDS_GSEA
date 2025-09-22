#!/usr/bin/env python
# coding: utf-8

# ### Importing and quality checks on the data

# In[ ]:


import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

p53_class = pd.read_csv('p53_mutant_class.csv', index_col=0)
data = pd.read_csv('p53_data.csv', index_col=0)
data = np.log2(data) # use the log2 transformation for fold changes and symmetry
gene_sets = pd.read_csv('gene_set_label_df.csv', index_col=0)


# In[13]:


# let's just check are all of the cell lines found in the data?
cells_in_p53 = p53_class.index
cells_in_data = data.columns
# is there any thing non-overlapping in either
if not (set(cells_in_p53) - set(cells_in_data)):
    print("All cell lines in p53 are found in data.")
else:
    print("Some cell lines in p53 are not found in data.")

# let's also check that all of the genes in the data matrix are found in p53
genes_in_gene_set = gene_sets.columns
genes_in_data = data.index
if not (set(genes_in_data) - set(genes_in_gene_set)):
    print("All genes in data are found in gene sets.")
else:
    print("Some genes in data are not found in gene sets.")
    print(len(set(genes_in_data) - set(genes_in_gene_set)) / len(set(genes_in_data)))


# In[20]:


# Let's check that the data appear to be consistent across cell lines, ensuring I can make comparisons
# that normalization has occurred between different arrays
plt.boxplot(data)
plt.show()


# In[26]:


# Let's just explore the gene sets, how many total labels are there? and what are their distributions?
plt.hist(gene_sets.sum(axis=1), bins=100)
plt.xlabel("Number of Genes")
plt.ylabel("Frequency")
plt.title("Distribution of Gene Set Sizes")
plt.show()
# Most of these gene sets label a small number of genes.


# In[29]:


# Finally let's check the number of WT and Mutant cell lines
print("Number of WT cell lines: %d" % sum(p53_class['MUTANT'] == 0))
print("Number of Mutant cell lines: %d" % sum(p53_class['MUTANT'] == 1))

