#!/usr/bin/perl
push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');
 
use CGI;
$cgi = new CGI;

if($ARGV[0] eq ''){
  error("leagueID not specified");
}

$leagueid = $ARGV[0];
openleague($leagueid);

$login = $cgi->param('login');
$pass = $cgi->param('pass');

if($login eq 'admin' and encrypt($pass) eq $roster{'admin'}[$l_pass]){
  $w1 = $cgi->param('w1');
  $w2 = $cgi->param('w2');
  
  if($w1 eq $w2){
    error("A wrestler may not fight himself");
    exit;
  }

  if(exists($roster{$w1}) == 0){
    error("$w1 no longer exists");
    exit;
  }
  if(exists($roster{$w2}) == 0){
    error("$w2 no longer exists");
    exit;
  }
  if($roster{$w1}[$c_hasopp]){
    ($opplogin,$type,$title) = split(/\+/,$roster{$w1}[$c_challenges]);
    if(exists($roster{$opplogin})){
      $roster{$opplogin}[$c_challenges] = "";
      $roster{$opplogin}[$c_hasopp] = 0;
    }
  }
  if($roster{$w2}[$c_hasopp]){
    ($opplogin,$type,$title) = split(/\+/,$roster{$w2}[$c_challenges]);
    if(exists($roster{$opplogin})){
      $roster{$opplogin}[$c_challenges] = "";
      $roster{$opplogin}[$c_hasopp] = 0;
    }
  }
  $roster{$w1}[$c_challenges] = "$w2+0+";
  $roster{$w1}[$c_hasopp] = 1;
  $roster{$w2}[$c_challenges] = "$w1+0+";
  $roster{$w2}[$c_hasopp] = 1;

  saveleague($leagueid);
  printadmin();
}else{
  error("You do not have access to this script");
  exit;
}