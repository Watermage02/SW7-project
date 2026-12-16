Tutorials used : 
- https://youtu.be/hn80mWvP-9g?si=8udZhHPbsJFg7fJm
- https://www.youtube.com/watch?v=Fu_YFp-9xoQ


Application details : 
- React
- Typescript + react compiler
- Oxlint
- Vite
- Recharts

Local API authentication test:
- Copy `.env.local.example` to `.env.local` in `P7_WEBSITE`.
- Set `VITE_CLIENT_ID` and `VITE_CLIENT_SECRET` to the service client credentials.
- Restart Vite with `npm run dev`, then select a room/date and save.
- This exposes the credentials in the browser bundle and is only suitable for a local test. Do not publish or deploy this frontend configuration.

How to run application : 
- Go to the Front end directory : cd Frontend
    - Run : npm install
    - To install recharts : npm install recharts
    - To start server : npm run dev
    - To close server  : kill terminal or q + enter

How to run frontend unit tests : 
- Test files are located in test folder.
- Uses Vitest and React testing library
- Go to P7_Website directory
- write "npm test" in terminal. 

How to run backend unit test : 
- Test files are located in test folder
- Uses ...
- 



Authorization : 
Authorization to the API happens in the .env file, which is not visible in the termius interface but is there when you acess the source of the website folder through terminal. 
