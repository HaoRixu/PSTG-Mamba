import argparse
from prepare import *
from train_PSTGmamba import *
from train_rnn import *


parser = argparse.ArgumentParser(description='Train & Test PSTG_Mamba for traffic/weather/flow forecasting')

# choose dataset
parser.add_argument('-dataset', type=str, default='cmip', help='which dataset to run [options: cmip, soda, oras]')
# choose model
parser.add_argument('-model', type=str, default='PSTGmamba', help='which model to train & test [options: PSTGmamba, lstm]')
# choose number of node features. For soda dataset, you should set mamba_features=307; For cmip dataset, mamba_features=184; For oras, mamba_features=80
parser.add_argument('-mamba_features', type=int, default=307, help='number of features for the PSTGmamba model [options: 307,184,80]')

args = parser.parse_args()

###### loading data #######
    
if args.dataset =='cmip':
    print("\nLoading CMIP Dataset...")
    speed_matrix = pd.read_csv('/root/PSTG_Mamba/CMIP_Dataset/cmip.csv',sep=',')
    A = np.load('/root/PSTG_Mamba/CMIP_Dataset/cmip_adj_mat.npy')

elif args.dataset == 'soda':
    print("\nLoading SODA data...")
    speed_matrix = pd.read_csv('/root/PSTG_Mamba/SODA_Dataset/soda.csv',sep=',')
    A = np.load('/root/PSTG_Mamba/SODA_Dataset/soda_adj.npy')

elif args.dataset == 'oras':
    print("\nLoading ORAS data...")
    speed_matrix = pd.read_csv('/root/PSTG_Mamba/ORAS_Dataset/oras.csv',sep=',')
    A = np.load('/root/PSTG_Mamba/ORAS_Dataset/oras_adj.npy')


print("\nPreparing train/test data...")
#train_dataloader, valid_dataloader, test_dataloader, max_value_speed = PrepareDataset(speed_matrix, BATCH_SIZE=64)
train_dataloader, valid_dataloader, test_dataloader, max_value = PrepareDataset(speed_matrix, BATCH_SIZE=48)

# models you want to use
if args.model == 'PSTGmamba':
    print("\nTraining PSTGmamba model...")
    PSTGmamba, PSTGmamba_loss = TrainSTG_Mamba(train_dataloader, valid_dataloader, A, K=3, num_epochs=200, mamba_features=args.mamba_features)
    print("\nTesting PSTGmamba model...")
    results = TestSTG_Mamba(PSTGmamba, test_dataloader, max_value)


elif args.model == 'lstm':
    print("\nTraining lstm model...")
    lstm, lstm_loss = TrainLSTM(train_dataloader, valid_dataloader, num_epochs=200)
    print("\nTesting lstm model...")
    results = TestLSTM(lstm, test_dataloader, max_value)

