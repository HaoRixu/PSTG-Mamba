# PSTG-Mamba: Physics-Modulated Spatiotemporal Graph Learning via Selective State Space Model for Interpretable Long-Lead ENSO Prediction

The code repository is now available. This is the official repository of our work `PSTG-Mamba`.



## Requirements

- PyTorch
- Python
- numpy
- pandas
- einops
- scipy
- pyyaml
- future
- torchdiffeq
- Matplotlib
- netCDF4
- Basemap
- argparse
- dataclasses
- typing
- time
- math


## Project Code Architecture

```
/root/PSTG_Mamba/  
              |  
              |CMIP_Dataset/  
              |              |cmip_adj_mat.npy  
              |              |cmip.csv  
              |SODA_Dataset/  
              |              |soda_adj.npy  
              |              |soda_flow.csv  
              |ORAS_Dataset/  
              |              |oras_adj.npy  
              |              |oras_flow.csv  
              |Figure/
              |              |Overview_of_PSTG-Mamba.jpg
              |Analysis/
              |              |Figure2
              |              |Figure3
              |              |Figure4
              |              |FigureS1-7
              |  
              |main.py  
              |modules.py  
              |prepare.py  
              |PSTGMamba.py  
              |train_PSTGmamba.py  
              |train_rnn.py
              |ode_func.py
              |diffeq_solver.py
```


## Datasets

(1) CMIP6: `CMIP6` dataset is a multi-model climate simulation dataset that provides gridded variables from a range of global climate models, along with various scenario-based projections and derived climate diagnostics. You can find the data at [here](https://esgf-node.llnl.gov/projects/cmip6/).

(2) SODA: `SODA` is an ocean reanalysis data set consisting of gridded variables for the global ocean, as well as several derived fields. You can also access the data at [here](https://www2.atmos.umd.edu/~ocean/).  

(3) ORAS5: `ORAS5` is a global ocean reanalysis monthly data from 1958 to present. You can find the data at [here](https://www.ecmwf.int/en/forecasts/dataset/ocean-reanalysis-system-5).


## Model Architecture

![PSTG-Mamba Architecture](./Figure/Overview_of_PSTG-Mamba.jpg)

## Model Training/Testing

Using the following commands to Train/Test PSTG_Mamba model on `CMIP6`, `SODA`, `ORAS5` respectively. You can also optionally change the model parameters in the file `main.py`.

```bash
# CMIP
python main.py -dataset=cmip -model=PSTG_Mamba -mamba_features=184

```

```bash
# SODA
python main.py -dataset=soda -model=PSTG_Mamba -mamba_features=307

```

```bash
# ORAS
python main.py -dataset=oras -model=PSTG_Mamba -mamba_features=80
```




## Citation

If you find this repository useful in your own research, please cite our work.

